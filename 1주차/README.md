## 📅 1주차 상세 계획 — Python 백엔드 개발환경 세팅 & 기본기 다지기

### 🎯 **목표**

- Django 백엔드 프로젝트를 개발할 수 있는 환경 세팅
- 협업 시 코드 품질과 통일성을 유지할 수 있는 도구 세팅
- Python 문법/패키징/테스트 감각 되살리기

---

## 🔸 **Day 1 — 개발환경 세팅**

## 해야 할 일

1. **Python 버전 매니저 설치**

   - Windows: [pyenv-win](https://github.com/pyenv-win/pyenv-win) 설치
   - macOS/Linux: `brew install pyenv`

   ```bash
   pyenv install 3.11.9
   pyenv global 3.11.9
   python --version  # 3.11.9 확인

   ```

2. **가상환경 생성**

   ```bash
   python -m venv venv
   source venv/bin/activate  # (Windows: venv\Scripts\activate)

   ```

3. **필수 패키지 설치**

   ```bash
   pip install django djangorestframework pytest black isort ruff pre-commit

   ```

4. **VS Code 세팅**
   - Python 확장팩 설치
   - “Format on Save” 켜기
   - `.vscode/settings.json` 파일에 다음 내용 추가:
     ```json
     {
       "python.formatting.provider": "black",
       "editor.formatOnSave": true,
       "editor.codeActionsOnSave": {
         "source.organizeImports": true
       }
     }
     ```

---

## 🔸 **Day 2 — Git & 브랜치 전략 정리**

## 해야 할 일

1. **Git 초기화**

   ```bash
   git init
   echo "venv/" >> .gitignore
   echo "__pycache__/" >> .gitignore

   ```

2. **브랜치 전략**

   - main: 배포용
   - dev: 개발 통합용
   - feat/\*: 기능별 브랜치

   ```bash
   git checkout -b dev
   git checkout -b feat/setup

   ```

3. **pre-commit 설정**

   ```bash
   pre-commit install

   ```

   `.pre-commit-config.yaml` 생성:

   ```yaml
   repos:
     - repo: https://github.com/psf/black
       rev: 23.7.0
       hooks:
         - id: black
     - repo: https://github.com/PyCQA/isort
       rev: 5.12.0
       hooks:
         - id: isort
     - repo: https://github.com/charliermarsh/ruff-pre-commit
       rev: v0.0.292
       hooks:
         - id: ruff
   ```

4. **첫 커밋**

   ```bash
   git add .
   git commit -m "chore: initial setup with pre-commit hooks"
   git push origin feat/setup

   ```

---

## 🔸 **Day 3 — Python 기본기 점검**

## 해야 할 일

- Python 문법/타입힌트 복습 (특히 함수형·객체형)
- pathlib, typing, dataclass 등 실무 자주 쓰는 표준모듈 익히기
- 리스트 컴프리헨션, 딕셔너리 언패킹 등도 다시 점검

**연습문제 예시:**

1. 리스트 중 짝수만 제곱하기
2. JSON 파일 읽어서 특정 key의 값 출력하기
3. dataclass를 이용해 객체 직렬화하기

**예시 코드**

```python
from dataclasses import dataclass
from typing import List

@dataclass
class User:
    name: str
    age: int

    def greet(self) -> str:
        return f"Hello, I'm {self.name} ({self.age})"

users: List[User] = [User("보경", 23), User("민아", 22)]
for u in users:
    print(u.greet())

```

---

## 🔸 **Day 4 — pytest로 테스트 익히기**

## 해야 할 일

1. **pytest 설치 확인**

   ```bash
   pip install pytest
   pytest --version

   ```

2. **테스트 작성 연습**

   ```python
   # tests/test_sum.py
   def add(a, b):
       return a + b

   def test_add():
       assert add(2, 3) == 5

   ```

3. **테스트 실행**

   ```bash
   pytest -v

   ```

4. **테스트 폴더 구조**

   ```
   project_root/
     ├── src/
     │   └── main.py
     ├── tests/
     │   └── test_main.py

   ```

---

## 🔸 **Day 5~6 — 미니 실습: CLI 프로그램 2개**

## 과제 예시

1. **CLI Todo 관리기**
   - `add`, `list`, `delete` 명령어 지원
   - 파일에 JSON 형식으로 저장
2. **CLI 파일 정리기**
   - 특정 폴더 내 파일을 확장자별로 정리 (예: images/, docs/, etc.)

예시:

```bash
python todo.py add "Django 공부하기"
python todo.py list
python organize.py ./Downloads

```

1. pytest로 각 기능 테스트하기
   - add 함수, delete 함수에 대해 단위테스트 작성

---

## 🔸 **Day 7 — 정리 및 회고**

## 해야 할 일

- `.gitignore`, `README.md`, `requirements.txt` 정리
- 프로젝트 디렉토리 구성 점검:
  ```
  backend-template/
  ├── src/
  │   ├── __init__.py
  │   └── main.py
  ├── tests/
  ├── .pre-commit-config.yaml
  ├── requirements.txt
  ├── README.md
  └── .gitignore

  ```
- README에 다음 섹션 추가:
  - ✅ 설치 방법
  - ✅ 코드 스타일 규칙
  - ✅ 브랜치 네이밍 규칙
  - ✅ 테스트 실행법
