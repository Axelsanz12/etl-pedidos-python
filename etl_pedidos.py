CREATE DATABASE Practica;
GO
USE Practica;
GO

CREATE TABLE Pedidos (
    Id INT, Cliente VARCHAR(20), fecha DATE, monto DECIMAL(10,2)
);
INSERT INTO Pedidos VALUES
(1,'Ana','2026-01-05',100),(2,'Ana','2026-02-10',250),
(3,'Luis','2026-01-20',80),(4,'Luis','2026-03-02',120),
(5,'Luis','2026-03-15',60),(6,'Eva','2026-02-01',300);
