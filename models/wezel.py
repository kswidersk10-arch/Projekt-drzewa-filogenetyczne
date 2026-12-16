class Wezel:
    """
    Węzeł drzewa filogenetycznego

    Atrybuty:
        etykieta (str): Etykieta liścia, dla węzłów wewnętrznych: None
        dzieci (list): Lista potomków węzła, dla liści: None

    """

    def __init__(self,etykieta,dzieci):
        self.etykieta = etykieta
        self.dzieci = dzieci

    def __repr__(self):
        if self.etykieta is not None:
            return f"Liść({self.etykieta!r})"
        return f"Węzeł({self.dzieci!r})"