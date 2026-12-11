# 설치 필요
# !pip install pandas sqlalchemy pymysql cryptography

# csv 파일 저장 시 터미널에서 아래 명령 실행
# python {py 파일이 저장된 경로}/{파일명.py}

# SQL 덤프 파일의 테이블을 csv 파일로 저장

import pandas as pd
from sqlalchemy import create_engine
from getpass import getpass
import os

save_path = "{csv 파일을 저장할 경로}"  # 오류가 발생할 경우 '/' 슬래시로 변경해보세요
tables = []                          # csv로 저장할 테이블명 입력
db_name = "{DB명}"                   # 덤프를 불러올 DB 이름

pw = getpass("MySQL 비밀번호: ")
engine = create_engine(f"mysql+pymysql://root:{pw}@localhost/{db_name}")

# 데이터 추출 후 csv 파일로 저장
for table in tables:
    df = pd.read_sql(f"SELECT * FROM {table}", engine)  # 엔진을 사용해서 데이터 요청
    df.to_csv(os.path.join(save_path, f'{table}.csv'), index=False, encoding='utf-8-sig')
    print(f"완료! {table}.csv 생성됨")

# 엔진 종료(DB 연결 종료)
engine.dispose()

# 저장된 csv 파일의 행·열 확인
print("\n--- 저장 결과 확인 ---")
for table in tables:
    file_path = os.path.join(save_path, f"{table}.csv")
    df = pd.read_csv(file_path)
    print(f"[{table}.csv] 행: {df.shape[0]}개, 열: {df.shape[1]}개")