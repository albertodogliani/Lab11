from database.DB_connect import DBConnect
from model.stazione import Stazione


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO

    @staticmethod
    def get_connessioni_anno_selezionato(anno : int):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = ("""SELECT id_stazione1, id_stazione2
                    FROM tratta
                    WHERE anno <= %s
                    """)
        try:
            cursor.execute(query, (anno,))
            for row in cursor:
                result.append((row["id_stazione1"], row["id_stazione2"]))
        finally:
            cursor.close()
            conn.close()

        return result
        # result è una lista di tuple



    @staticmethod
    def get_all_stazioni():
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = ("""SELECT *
                    FROM stazione
                """)
        try:
            cursor.execute(query)
            for row in cursor:
                result.append(Stazione(**row))
        finally:
            cursor.close()
            conn.close()

        return result
        # result è una lista di oggetti Stazione






