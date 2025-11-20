# -*- coding: utf-8 -*-
import os
import shutil

# 소스 파일
source = "맥퀸쌤_프로필_최종.png"

# 대상 폴더 생성
os.makedirs("static/images", exist_ok=True)

# 대상 파일
destination = "static/images/mcqueen.png"

# 파일 복사
if os.path.exists(source):
    shutil.copy2(source, destination)
    print("Image copied successfully!")
else:
    print("Source file not found!")
