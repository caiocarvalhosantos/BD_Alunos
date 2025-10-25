create database bd_python;
use bd_python;

create table tb_aluno (
rm_aluno int primary key not null unique ,
nm_aluno varchar(75),
nr_idade int,
nm_curso varchar(90));

select * from tb_aluno;

insert into tb_aluno values (0001, 	'João Silva', 30, 'Ciência da Computação');
