import sqlite3

conn = sqlite3.connect("instituto.db")

conn.execute(
    """
    CREATE TABLE IF NOT EXISTS cursos (
        id INTEGER PRIMARY KEY,
        descripcion TEXT NOT NULL,
        horas INTEGER NOT NULL
    
    )
    """
)

conn.execute(
    """
    CREATE TABLE estudiante(
        id INTEGER PRIMARY KEY,
        nombre TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        fecha_nacimiento DATE NOT NULL
    )
    """
)

conn.execute(
    """
    CREATE TABLE IF NOT EXISTS incripciones(
        id INTEGER PRIMARY KEY,
        fecha TEXT NOT NULL,
        curso_id INTERGER NOT NULL,
        estudiante_id INTERGER NOT NULL,
        FOREIGN KEY (curso_id) REFERENCES cursos(id),
        FOREIGN KEY (estudiante_id) REFERENCES estudiante(id)
    )
    """
)


conn.execute(
    """
    INSERT INTO inscripciones (fecha,estudiante_id,curso_id)
    VALUES
    ('2024-10-31',1,1)
    """
)

conn.execute(
    """
    INSERT INTO inscripciones (fecha,estudiante_id,curso_id)
    VALUES
    ('2024-10-31',1,2)
    """
)

conn.commit()

#conn.execute(
#    """
#    INSERT INTO cursos (descripcion,horas)
#    VALUES ('Python de 0 a experto',40)
#   """
#)

#conn.execute(
#    """
#    INSERT INTO estudiante(nombre,apellidos, fecha_nacimiento)
#    VALUES
#    ('Bruno','Dias','1980-12-20')
#    """
#)
#conn.commit()

print("\nCURSOS")
cursor = conn.execute("SELECT * FROM cursos")
for row in cursor:
    print(row)

print("\nESTUDIANTES")
cursor = conn.execute("SELECT * FROM estudiantes")
for fila in cursor:
    print(fila)


print("\nINSCRIPCIONES")
cursor = conn.execute("SELECT * FROM inscripciones")
for fila in cursor:
    print(fila)