import pymysql
class Pessoa:

    def __init__(self,nome,peso,altura,conn):
        self.nome = nome
        self.peso = peso 
        self.altura = altura
        self.conn = conn.conn
    
    def cadastrar_pessoas(self)->bool:
            try:
                with self.conn.cursor() as cursor:
                    sql = "INSERT INTO cadastros (cad_nome,cad_altura,cad_peso) VALUES(%s,%s,%s)"
                    cursor.execute(sql,(self.nome,self.altura,self.peso))
                    self.conn.commit()
                    return True
            except pymysql.Error as e:
                print(f"[Erro] não foi possivel fazer o cadastro {e}")
                return False
            
    def listar(self,resultado):  
            for pessoa in resultado:
                print(f"|{pessoa['cad_codigo']:^10}"
                    f"|{pessoa['cad_nome']:^15}"
                    f"|{pessoa['cad_altura']:^10}"
                    f"|{pessoa['cad_peso']:^10}|")
            total = self.total_cadastros()
            print(f"Total cadastros: {total}") 
    
    def total_cadastros(self):
            with self.conn.cursor(pymysql.cursors.DictCursor) as cursor:
                sql =  "SELECT COUNT(cad_codigo) OVER() AS total from cadastros "
                cursor.execute(sql)
                resultado = cursor.fetchone()
                return resultado['total'] 
              
    def ultimo_codigo(self):
            with self.conn.cursor(pymysql.cursors.DictCursor) as cursor:
                sql = "SELECT MAX(cad_codigo) From cadastros"
                cursor.execute(sql)
                resultado = cursor.fetchone()
                return resultado['MAX(cad_codigo)']
            
    def ver_pessoas(self):
            try:
                with self.conn.cursor(pymysql.cursors.DictCursor) as cursor:
                    sql = "SELECT * FROM cadastros"
                    cursor.execute(sql)
                    resultado = cursor.fetchall()
                    self.listar(resultado)
            except pymysql.error as e:
                print(f"[Erro ] não foi possivel, {e}")
                return None
    
    def ver_pessoa(self,cod):
            try:
                with self.conn.cursor(pymysql.cursors.DictCursor) as cursor:
                    sql = "SELECT * FROM cadastros WHERE cad_codigo = %s"
                    cursor.execute(sql,(cod)) 
                    resultado = cursor.fetchone()
                    return resultado
            except pymysql.Error as e:
                print(f"[Erro] erro {e}")
    def verifica_codigo(self,cod):
            last = self.ultimo_codigo()
            if cod >last:
                print(f"Erro codigo maior do que numero de cadastros{cod} o ultimo é {last}")
                input("Pressione ENTER....  ")
                return False
            
    def exclusao(self,cod) -> bool: 
        self.verifica_codigo(cod)
        try:
            with self.conn.cursor() as cursor:
                sql ="DELETE FROM cadastros WHERE cad_codigo = %s"
                cursor.execute(sql,(cod))
                self.conn.commit()
                return True
        except pymysql.Error as e:
            print(f'[Erro] não foi possivel,{e}')
            input('Pressione ENTER')
            return False
            
    def atualizar(self,cod,nome,altura,peso):
        self.verifica_codigo(cod)
        try:
            with self.conn.cursor() as cursor:
                sql = "UPDATE cadastros SET cad_nome = %s, cad_altura = %s, cad_peso = %s WHERE cad_codigo = %s"
                cursor.execute(sql,(nome,altura,peso,cod))
                self.conn.commit()
                return True
        except pymysql.Error as e:
            print(f'[Erro] não foi possivel,{e}')
            input('Pressione ENTER')
            return False