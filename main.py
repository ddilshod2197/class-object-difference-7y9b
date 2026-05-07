class Arxitektor:
    def __init__(self, ism, familiya, yosh):
        self.ism = ism
        self.familiya = familiya
        self.yosh = yosh

    def info(self):
        return f"Ism: {self.ism}, Familiya: {self.familiya}, Yosh: {self.yosh}"

class ArxitektorDasturchi:
    def __init__(self, ism, familiya, yosh, tajriba):
        self.ism = ism
        self.familiya = familiya
        self.yosh = yosh
        self.tajriba = tajriba

    def info(self):
        return f"Ism: {self.ism}, Familiya: {self.familiya}, Yosh: {self.yosh}, Tajriba: {self.tajriba}"

arxitektor = Arxitektor("Ali", "Valiyev", 30)
arxitektor_dasturchi = ArxitektorDasturchi("Ali", "Valiyev", 30, "Google va Meta tajribasi")

print(arxitektor.info())
print(arxitektor_dasturchi.info())
```

```python
class Arxitektor:
    def __init__(self, ism, familiya, yosh):
        self.ism = ism
        self.familiya = familiya
        self.yosh = yosh

    def info(self):
        return f"Ism: {self.ism}, Familiya: {self.familiya}, Yosh: {self.yosh}"

class ArxitektorDasturchi(Arxitektor):
    def __init__(self, ism, familiya, yosh, tajriba):
        super().__init__(ism, familiya, yosh)
        self.tajriba = tajriba

    def info(self):
        return f"{super().info()}, Tajriba: {self.tajriba}"

arxitektor = Arxitektor("Ali", "Valiyev", 30)
arxitektor_dasturchi = ArxitektorDasturchi("Ali", "Valiyev", 30, "Google va Meta tajribasi")

print(arxitektor.info())
print(arxitektor_dasturchi.info())
