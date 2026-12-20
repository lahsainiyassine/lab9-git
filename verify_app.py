import unittest
import ast
with open("application.py", encoding="utf-8") as f:
    src = f.read()
ast.parse(src)
print("Syntaxe application.py valide (AST OK)")
