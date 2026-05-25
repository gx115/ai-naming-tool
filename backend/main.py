from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from langchain_deepseek import ChatDeepSeek
from langchain_core.messages import HumanMessage
import os
import json
from dotenv import load_dotenv

from database import engine, get_db, Base
from models import User, UserCreate, UserLogin, NameRequest, Token
from auth import (
    verify_password,
    get_password_hash,
    create_access_token,
    get_current_user,
)

load_dotenv()

Base.metadata.create_all(bind=engine)

def init_default_user():
    from database import SessionLocal
    db = SessionLocal()
    try:
        default_user = db.query(User).filter(User.username == "admin").first()
        if not default_user:
            hashed_password = get_password_hash("123456")
            new_user = User(username="admin", hashed_password=hashed_password)
            db.add(new_user)
            db.commit()
            print("默认用户已创建: admin / 123456")
    finally:
        db.close()

init_default_user()

app = FastAPI(title="AI智能取名器")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174", "http://localhost:5175"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


async def generate_names_by_ai(surname: str, gender: str, style: str, extra_info: str = None):
    """调用DeepSeek生成名字"""
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        return get_default_names(surname, gender, extra_info)

    try:
        llm = ChatDeepSeek(
            model="deepseek-chat",
            api_key=api_key,
            max_tokens=1000,
        )

        style_desc = {
            "古风": "古典优雅，有诗词意境，可以从古诗词中取名",
            "现代": "时尚大气，朗朗上口，符合当代审美",
            "英文": "英文名字，国际化，好听易记",
        }

        extra_prompt = ""
        if extra_info and extra_info.strip():
            extra_prompt = f"""
【特别重要】用户有以下特殊要求，必须严格遵守：
{extra_info}
请确保生成的名字符合以上特殊要求！"""

        prompt = f"""你是一个专业的取名大师。请根据以下要求生成3个名字：

【基本信息】
- 姓氏：{surname}
- 性别：{gender}
- 风格：{style_desc.get(style, style)}
{extra_prompt}

【输出要求】
每个名字需要包含：
1. name: 名字
2. analysis: 简短解析（15字以内）
3. details: 详细解析，包含：
   - meaning: 名字寓意（20字左右）
   - origin: 出处来源（诗词出处或文化典故，15字左右）
   - wuxing: 五行属性（10字左右）
   - score: 评分（90-100之间的数字）

请严格按照以下JSON数组格式返回，不要返回其他任何内容：
[{{"name": "{surname}XX", "analysis": "简短解析", "details": {{"meaning": "寓意", "origin": "出处", "wuxing": "五行", "score": 95}}}}]

现在请生成："""

        response = await llm.ainvoke([HumanMessage(content=prompt)])
        content = response.content.strip()

        if "[" in content and "]" in content:
            start = content.index("[")
            end = content.rindex("]") + 1
            json_str = content[start:end]
            names_list = json.loads(json_str)

            result = []
            for item in names_list[:3]:
                if isinstance(item, dict) and "name" in item:
                    details = item.get("details", {})
                    result.append({
                        "name": item.get("name", f"{surname}某"),
                        "analysis": item.get("analysis", "寓意美好"),
                        "details": {
                            "meaning": details.get("meaning", "寓意美好，前程似锦"),
                            "origin": details.get("origin", "文化传承"),
                            "wuxing": details.get("wuxing", "五行平衡"),
                            "score": details.get("score", 95),
                        }
                    })
            if len(result) >= 1:
                return result

        lines = [line.strip() for line in content.split("\n") if line.strip() and surname in line]
        if lines:
            return [{"name": lines[0], "analysis": "寓意美好", "details": {"meaning": "寓意美好，前程似锦", "origin": "文化传承", "wuxing": "五行平衡", "score": 95}}]

        return get_default_names(surname, gender, extra_info)

    except Exception as e:
        print(f"AI生成失败: {e}")
        return get_default_names(surname, gender, extra_info)


def get_default_names(surname: str, gender: str, extra_info: str = None):
    """获取默认名字"""
    male_names = [
        {"name": f"{surname}明轩", "analysis": "明智通达，气宇轩昂", "details": {"meaning": "明指明智，轩指气宇轩昂，寓意前途光明", "origin": "出自《楚辞》'明德惟馨'", "wuxing": "火土相生", "score": 96}},
        {"name": f"{surname}子墨", "analysis": "文采斐然，书香门第", "details": {"meaning": "子指才子，墨指文采，寓意才华横溢", "origin": "源自古代文人雅称", "wuxing": "水木相生", "score": 94}},
        {"name": f"{surname}星河", "analysis": "璀璨星河，志向远大", "details": {"meaning": "星指星辰，河指银河，寓意志向高远", "origin": "出自《滕王阁序》'星河鹭起'", "wuxing": "火水相济", "score": 95}},
        {"name": f"{surname}云舟", "analysis": "乘风破浪，一帆风顺", "details": {"meaning": "云指青云，舟指行舟，寓意前程似锦", "origin": "出自李白诗'直挂云帆济沧海'", "wuxing": "水木相生", "score": 93}},
        {"name": f"{surname}瑾瑜", "analysis": "怀瑾握瑜，品德高尚", "details": {"meaning": "瑾瑜皆为美玉，寓意品德高洁", "origin": "出自《楚辞》'怀瑾握瑜'", "wuxing": "火土相生", "score": 97}},
        {"name": f"{surname}清扬", "analysis": "清扬俊逸，风度翩翩", "details": {"meaning": "清指清雅，扬指飞扬，寓意气质出众", "origin": "出自《诗经》'有美一人，清扬婉兮'", "wuxing": "水木相生", "score": 94}},
        {"name": f"{surname}逸飞", "analysis": "飘逸飞扬，才华横溢", "details": {"meaning": "逸指飘逸，飞指飞扬，寓意自由洒脱", "origin": "出自李白诗'逸兴壮思飞'", "wuxing": "土水相济", "score": 95}},
        {"name": f"{surname}浩然", "analysis": "浩然正气，光明磊落", "details": {"meaning": "浩指浩大，然指正气，寓意正直坦荡", "origin": "出自《孟子》'浩然之气'", "wuxing": "水木相生", "score": 96}},
        {"name": f"{surname}思远", "analysis": "思虑深远，志存高远", "details": {"meaning": "思指思考，远指远方，寓意深谋远虑", "origin": "出自《诗经》'视尔不臧，我思不远'", "wuxing": "金土相生", "score": 93}},
        {"name": f"{surname}承泽", "analysis": "承天之泽，福泽绵长", "details": {"meaning": "承指承受，泽指恩泽，寓意福泽深厚", "origin": "出自《尚书》'承天之泽'", "wuxing": "金水相生", "score": 94}},
    ]

    female_names = [
        {"name": f"{surname}诗涵", "analysis": "诗意盎然，涵养深厚", "details": {"meaning": "诗指诗意，涵指涵养，寓意文雅有内涵", "origin": "源自古代才女文化", "wuxing": "金水相生", "score": 96}},
        {"name": f"{surname}梦瑶", "analysis": "美梦成真，温润如玉", "details": {"meaning": "梦指美梦，瑶指美玉，寓意美好珍贵", "origin": "出自《楚辞》'折琼枝以为羞兮'", "wuxing": "木火相生", "score": 95}},
        {"name": f"{surname}语嫣", "analysis": "语笑嫣然，美丽动人", "details": {"meaning": "语指言语，嫣指美好，寓意巧笑嫣然", "origin": "出自《洛神赋》'嫣然一笑'", "wuxing": "木土相生", "score": 94}},
        {"name": f"{surname}清韵", "analysis": "清雅脱俗，韵味悠长", "details": {"meaning": "清指清雅，韵指韵味，寓意气质高雅", "origin": "出自苏轼诗'清诗有味'", "wuxing": "水土相生", "score": 95}},
        {"name": f"{surname}若曦", "analysis": "温柔似水，晨曦初露", "details": {"meaning": "若指如同，曦指晨光，寓意希望光明", "origin": "出自《诗经》'东方未晞'", "wuxing": "木火相生", "score": 96}},
        {"name": f"{surname}雨桐", "analysis": "梧桐细雨，诗情画意", "details": {"meaning": "雨指细雨，桐指梧桐，寓意高洁优雅", "origin": "出自李清照词'梧桐更兼细雨'", "wuxing": "水木相生", "score": 94}},
        {"name": f"{surname}芷若", "analysis": "芷兰之香，若水柔情", "details": {"meaning": "芷指香草，若指温柔，寓意品性高洁", "origin": "出自《楚辞》'沅有芷兮澧有兰'", "wuxing": "木木相扶", "score": 95}},
        {"name": f"{surname}思颖", "analysis": "聪慧灵秀，脱颖而出", "details": {"meaning": "思指聪慧，颖指出众，寓意才智过人", "origin": "出自《史记》'颖脱而出'", "wuxing": "金木相济", "score": 93}},
        {"name": f"{surname}紫萱", "analysis": "高贵典雅，萱草忘忧", "details": {"meaning": "紫指高贵，萱指忘忧草，寓意快乐无忧", "origin": "出自《诗经》'焉得谖草'", "wuxing": "金木相济", "score": 94}},
        {"name": f"{surname}欣悦", "analysis": "欣欣向荣，喜悦常伴", "details": {"meaning": "欣指欣喜，悦指愉悦，寓意快乐幸福", "origin": "出自《论语》'学而时习之，不亦说乎'", "wuxing": "木金相济", "score": 93}},
    ]

    import random
    names_pool = male_names if gender == "男" else female_names
    random.shuffle(names_pool)

    if extra_info and extra_info.strip():
        for name in names_pool[:3]:
            name["details"]["meaning"] = f"{name['details']['meaning']}，特别寓意：{extra_info[:15]}"

    return names_pool[:3]


@app.post("/api/register", response_model=dict)
def register(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.username == user.username).first()
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="用户名已存在")
    hashed_password = get_password_hash(user.password)
    new_user = User(username=user.username, hashed_password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "注册成功"}


@app.post("/api/login", response_model=Token)
def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == user.username).first()
    if not db_user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="用户名或密码错误")
    access_token = create_access_token(data={"sub": db_user.username})
    return {"access_token": access_token, "token_type": "bearer"}


@app.post("/api/generate-name")
async def generate_name(request: NameRequest, current_user: User = Depends(get_current_user)):
    try:
        names = await generate_names_by_ai(request.surname, request.gender, request.style, request.extra_info)
        return {"names": names}
    except Exception as e:
        print(f"生成名字失败: {e}")
        names = get_default_names(request.surname, request.gender, request.extra_info)
        return {"names": names}


@app.post("/api/refresh-names")
async def refresh_names(request: NameRequest, current_user: User = Depends(get_current_user)):
    try:
        names = await generate_names_by_ai(request.surname, request.gender, request.style, request.extra_info)
        return {"names": names}
    except Exception as e:
        print(f"刷新名字失败: {e}")
        names = get_default_names(request.surname, request.gender, request.extra_info)
        return {"names": names}


@app.get("/api/me")
async def get_me(current_user: User = Depends(get_current_user)):
    return {"username": current_user.username}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
