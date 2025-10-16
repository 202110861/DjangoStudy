from dataclasses import dataclass
from typing import List


@dataclass
class User:
    name: str
    age: int

    def greet(self) -> str:
        return f"Hello, I'm {self.name} ({self.age})"


users: List[User] = [User("보경", 23), User("미나", 24)]
for u in users:
    print(u.greet())
