CREATE DATABASE ouvidoria_guilherme;

USE ouvidoria_guilherme;

CREATE TABLE reclamacoes (
    codigo int auto_increment,
    nome_usuario varchar(50),
    descricao varchar(200),
    primary key (codigo)
);

select * from reclamacoes;