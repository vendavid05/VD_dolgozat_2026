class megrendelo:
    def __init__(self,datum:str,rendeles_szama:str,email_cim:str):
        self.datum=datum
        self.rendeles_szama=rendeles_szama
        self.email_cim=email_cim
    def __str__(self):
        return f"{self.datum} ({self.rendeles_szama}) - {self.email_cim}" 