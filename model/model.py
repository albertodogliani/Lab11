import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._stazioni = DAO.get_all_stazioni()
        self._dizionario = {}




    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G.clear()
        for stazione in self._stazioni:
            self._dizionario[stazione.id] = stazione

        connessioni = DAO.get_connessioni_anno_selezionato(year)
        for id1, id2 in connessioni:
            s1 = self._dizionario[id1]
            s2 = self._dizionario[id2]
            self.G.add_edge(s1, s2)


    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return len(list(self.G.neighbors(node)))

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return len(list(nx.connected_components(self.G)))


    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO
        a = self.stazioni_raggiungibili_1(start)
        b = self.stazioni_raggiungibili_2(start)
        return a
        # return b


    def stazioni_raggiungibili_1(self, start):
        # Direttamente da Networkx
        albero = nx.bfs_tree(self.G, start)
        lista_stazioni = list(albero.nodes)
        lista_stazioni.remove(start)
        return lista_stazioni


    def stazioni_raggiungibili_2(self, start):
        visitati = [] # Le stazioni in cui sono gia passato
        da_visitare = []
        da_visitare.append(start)

        # Termina con da_visitare vuota, cioe continua finche ci sono stazioni in coda
        while len(da_visitare) > 0:
            # Elimino primo elemento della coda
            nodo = da_visitare.pop(0)
            if nodo not in visitati:
                visitati.append(nodo) # Lo aggiungo a visitati se mancante
                for vicino in self.G.neighbors(nodo):
                    if vicino not in visitati:
                        da_visitare.append(vicino) # Aggiunge vicino a da_visitare

        visitati.remove(start)
        return visitati








