import mysql.connector

config_conexao = {
    "host": "localhost",
    "user": "root",
    "password": "1234",
    "database": "bd_python"
}

try:
    conexao = mysql.connector.connect(**config_conexao)
    if conexao.is_connected():
        print("Conexao com o BD estabelecida")
        
        cursor = conexao.cursor()
        status = 0

        while status == 0:
            opcao = int (input("Selecione uma opção: \n 1-INSERIR \n 2-EDITAR \n 3-EXCLUIR \n 4-LISTAR \n 5-SAIR"))
            if opcao == 1:
                rm = int(input("Insira o RM do aluno: "))
                nome = input("Insira o nome do aluno:  ")
                idade = int(input("Insira a idade do aluno:  "))
                curso = input("Insira o curso do aluno:  ")

                preparasql= f"insert into tb_aluno values ({rm},{nome}, {idade},{curso};)  "
                print (preparasql)
                sql = preparasql

                cursor.execute(sql)
                print("Executado com sucesso!")
            elif opcao == 2:
                rmAluno = int(input("Insira o RM do aluno fará: "))
                novoCurso = input("Insira o novo curso que o aluno fará: ")
                sql = f"update tb_aluno SET nm_curso = {novoCurso} WHERE rm_aluno = {rmAluno}"
                sql = preparasql
                cursor.execute(sql)
            elif opcao == 3:
                rmAluno = int(input("Insira o RM do aluno:  "))
                preparasql = f"Delete from tb_aluno where rm_aluno = {rmAluno}"
                sql = preparasql
            elif opcao == 4:
                sql = 'select*from tb_aluno'
                lista = cursor.execute(sql)
                print(lista)

            elif opcao == 5:
                status = 1

except mysql.connector.Error as erro:
    print (f"Erro ao conectar ao BD: {erro}")
finally:
    cursor.close()
    conexao.close()
    print("Encerrado")