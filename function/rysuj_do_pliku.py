import plotly.graph_objects as go

def wspolrzedneX_lisci(drzewo):
    """
        Tworzy listę etykiet liści drzewa.

        Args:
            drzewo: Korzeń drzewa, dla którego wyznaczane są etykiety liści.

        Returns:
            Lista etykiet liści.
        """

    liscie = []

    #Sprawdzenie, czy węzeł jest liściem
    if drzewo.etykieta is not None:
        liscie.append(drzewo.etykieta)
    else:
        #Rekurencyjne wyszukiwanie liści w poddrzewach
        for dziecko in drzewo.dzieci:
            liscie.extend(wspolrzedneX_lisci(dziecko))

    return liscie


def wspolrzednaX_wezla(wezel, liscie):
    """
        Wyznacza współrzędną X węzła. Dla liścia jest to jego indeks na liście liści,
        a dla węzła wewnętrznego średnia arytmetyczna współrzędnych jego dzieci.

        Args:
            wezel: Węzeł, którego współrzędna jest wyznaczana.
            liscie: Lista etykiet liści drzewa.

        Returns:
            Współrzędna X węzła.
        """

    if(wezel.etykieta is not None):
        return liscie.index(wezel.etykieta)
    else:
        wspolrzedneX_dzieci = []

        #Wyznaczanie współrzędnych X dzieci węzła
        for dziecko in wezel.dzieci:
            wspolrzedneX_dzieci.append(wspolrzednaX_wezla(dziecko,liscie))

        #Współrzędna X węzła wewnętrznego jest średnią współrzędnych jego dzieci
        suma = 0
        for i in wspolrzedneX_dzieci:
            suma+=i
        return suma/len(wspolrzedneX_dzieci)

def wspolrzednaY_wezla(wezel):
    """
       Wyznacza współrzędną Y węzła na podstawie jego położenia w drzewie.
       Liście otrzymują współrzędną 0, a węzły wewnętrzne wartość o 1 większą
       od maksymalnej współrzędnej ich dzieci.

       Args:
           wezel: Węzeł, którego współrzędna jest wyznaczana.

       Returns:
           Współrzędna Y węzła.
       """

    if(wezel.etykieta is not None):
        return 0

    else:
        wspolrzedneY_dzieci = []

        # Wyznaczanie współrzędnych Y dzieci węzła
        for dziecko in wezel.dzieci:
            wspolrzedneY_dzieci.append(wspolrzednaY_wezla(dziecko))

        return max(wspolrzedneY_dzieci) + 1

def wspolrzedne_wezlow(drzewo,punkty, wspolrzednex_liści):
    """
        Rekurencyjnie wyznacza współrzędne wszystkich węzłów drzewa.

        Args:
            drzewo: Węzeł, od którego rozpoczyna się wyznaczanie współrzędnych.
            punkty: Lista, do której dodawane są współrzędne węzłów.
            wspolrzednex_liści: Lista etykiet liści określająca ich położenie na osi X.

        Returns:
            Lista krotek zawierających współrzędne X, Y oraz etykietę węzła.
            Węzły wewnętrzne mają etykietę None.
        """

    #Dodawanie współrzędnych liścia do listy punktów
    if(drzewo.etykieta is not None):
        punkty.append((wspolrzednaX_wezla(drzewo,wspolrzednex_liści),wspolrzednaY_wezla(drzewo),drzewo.etykieta))

    else:
        #Dodawanie współrzędnych węzła wewnętrznego
        punkty.append((wspolrzednaX_wezla(drzewo, wspolrzednex_liści), wspolrzednaY_wezla(drzewo), None))

        #Rekurencyjne przechodzenie przez dzieci węzła
        for wezel in drzewo.dzieci:
            wspolrzedne_wezlow(wezel,punkty,wspolrzednex_liści)

    return punkty

def wspolrzedne_linii(wezel, liscie, x, y):
    """
        Wyznacza współrzędne odcinków łączących rodziców z dziećmi.

        Args:
            wezel: Węzeł, od którego rozpoczyna się wyznaczanie połączeń.
            liscie: Lista etykiet liści drzewa.
            x: Lista współrzędnych X odcinków.
            y: Lista współrzędnych Y odcinków.

        Returns:
            Dwie listy współrzędnych X i Y. Wartości None oddzielają kolejne odcinki.
        """

    if wezel.etykieta is None:
        for dziecko in wezel.dzieci:

            #Dodawanie współrzędnych początku i końca odcinka
            x.extend([wspolrzednaX_wezla(wezel,liscie),wspolrzednaX_wezla(dziecko,liscie),None])
            y.extend([wspolrzednaY_wezla(wezel),wspolrzednaY_wezla(dziecko),None])

            #Rekurencyjne wyznaczanie kolejnych odcinków w poddrzewach
            if dziecko.etykieta is None:
                wspolrzedne_linii(dziecko,liscie,x,y)
    return x,y


def rysuj_drzewo_do_pliku(drzewo, output):
    """
        Tworzy wizualizację drzewa filogenetycznego i zapisuje ją do pliku HTML.

        Args:
            drzewo: Korzeń drzewa przeznaczonego do wizualizacji.
            output: Ścieżka i nazwa pliku HTML, w którym zostanie zapisana wizualizacja.

        Returns:
            None.
        """

    #Wyznaczanie współrzędnych wszystkich węzłów
    liscie = wspolrzedneX_lisci(drzewo)
    punkty = []
    wynik = wspolrzedne_wezlow(drzewo, punkty, liscie)

    #Wyznaczenie etykiet oraz współrzędnych liści
    x_punkty = []
    y_punkty = []
    etykiety = []

    for i in wynik:
        if i[2] is not None:
            x_punkty.append(i[0])
            y_punkty.append(i[1])
            etykiety.append(i[2])

    #Wyznaczenie współrzędnych linii łączących węzły
    x_linie = []
    y_linie = []

    wspolrzedne_linii(drzewo, liscie, x_linie, y_linie)

    #Tworzenie figury i ustawianie jej wyglądu
    fig = go.Figure()

    fig.update_layout(
        showlegend=False,
        plot_bgcolor="rgba(0,0,0,0)",

        #Usunięcie osi układu współrzędnych oraz siatki
        xaxis=dict(visible=False, showgrid=False),
        yaxis=dict(visible=False, showgrid=False),

        #Ustawienie marginesu
        margin=dict(l=40, r=40, t=40, b=40))

    #Dodawanie gałęzi do wykresu
    fig.add_trace(go.Scatter(
        line=dict(width=3, color="darkslategray"),
        x = x_linie,
        y = y_linie,
        mode="lines",))

    #Dodawanie etykiet liści do wykresu
    fig.add_trace(go.Scatter(
        marker=dict(size=10, color = "darkslategray"),
        x = x_punkty,
        y = y_punkty,
        text=etykiety,
        mode="markers+text",
        textposition="bottom center",
        textfont = dict(size=30)))

    #Zapisywanie drzewa do pliku html
    fig.write_html(output)
