from flask import Flask,render_template,request,redirect,url_for
import mysql.connector

app=Flask(__name__)

def get_db():
    return mysql.connector.connect(host='localhost',user='root',password='',database='bd_proyecto_oficial')

# ==================== CRUD PROYECTOS ====================
@app.route('/')
def index_proyectos():
    conn=get_db()
    cursor=conn.cursor(dictionary=True)
    sql="SELECT p.id, p.nombre, p.descripcion, c.nombre AS cliente, e.nombre AS estado FROM Proyectos p JOIN Clientes c ON p.cliente_id=c.id JOIN EstadosProyecto e ON p.estado_id=e.id"
    cursor.execute(sql)
    proyectos=cursor.fetchall()
    conn.close()
    return render_template('proyectos/index.html',proyectos=proyectos)

@app.route('/proyectos/crear',methods=['GET','POST'])
def crear_proyecto():
    conn=get_db()
    cursor=conn.cursor(dictionary=True)
    if request.method=='POST':
        nom=request.form['nombre']
        desc=request.form['descripcion']
        cli=request.form['cliente_id']
        est=request.form['estado_id']
        sql="INSERT INTO Proyectos (nombre,descripcion,cliente_id,estado_id) VALUES (%s,%s,%s,%s)"
        cursor.execute(sql,(nom,desc,cli,est))
        conn.commit()
        conn.close()
        return redirect(url_for('index_proyectos'))
    cursor.execute("SELECT * FROM Clientes")
    clientes=cursor.fetchall()
    cursor.execute("SELECT * FROM EstadosProyecto")
    estados=cursor.fetchall()
    conn.close()
    return render_template('proyectos/crear.html',clientes=clientes,estados=estados)

@app.route('/proyectos/editar/<int:id>',methods=['GET','POST'])
def editar_proyecto(id):
    conn=get_db()
    cursor=conn.cursor(dictionary=True)
    if request.method=='POST':
        nom=request.form['nombre']
        desc=request.form['descripcion']
        cli=request.form['cliente_id']
        est=request.form['estado_id']
        sql="UPDATE Proyectos SET nombre=%s, descripcion=%s, cliente_id=%s, estado_id=%s WHERE id=%s"
        cursor.execute(sql,(nom,desc,cli,est,id))
        conn.commit()
        conn.close()
        return redirect(url_for('index_proyectos'))
    cursor.execute("SELECT * FROM Proyectos WHERE id=%s",(id,))
    proyecto=cursor.fetchone()
    cursor.execute("SELECT * FROM Clientes")
    clientes=cursor.fetchall()
    cursor.execute("SELECT * FROM EstadosProyecto")
    estados=cursor.fetchall()
    conn.close()
    return render_template('proyectos/editar.html',proyecto=proyecto,clientes=clientes,estados=estados)

@app.route('/proyectos/eliminar/<int:id>')
def eliminar_proyecto(id):
    conn=get_db()
    cursor=conn.cursor()
    cursor.execute("DELETE FROM Proyectos WHERE id=%s",(id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index_proyectos'))

# ==================== CRUD CLIENTES ====================
@app.route('/clientes')
def index_clientes():
    conn=get_db()
    cursor=conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Clientes")
    clientes=cursor.fetchall()
    conn.close()
    return render_template('clientes/index.html',clientes=clientes)

@app.route('/clientes/crear',methods=['GET','POST'])
def crear_cliente():
    if request.method=='POST':
        nom=request.form['nombre']
        cont=request.form['contacto']
        conn=get_db()
        cursor=conn.cursor()
        cursor.execute("INSERT INTO Clientes (nombre,contacto) VALUES (%s,%s)",(nom,cont))
        conn.commit()
        conn.close()
        return redirect(url_for('index_clientes'))
    return render_template('clientes/crear.html')

@app.route('/clientes/editar/<int:id>',methods=['GET','POST'])
def editar_cliente(id):
    conn=get_db()
    cursor=conn.cursor(dictionary=True)
    if request.method=='POST':
        nom=request.form['nombre']
        cont=request.form['contacto']
        cursor.execute("UPDATE Clientes SET nombre=%s, contacto=%s WHERE id=%s",(nom,cont,id))
        conn.commit()
        conn.close()
        return redirect(url_for('index_clientes'))
    cursor.execute("SELECT * FROM Clientes WHERE id=%s",(id,))
    cliente=cursor.fetchone()
    conn.close()
    return render_template('clientes/editar.html',cliente=cliente)

@app.route('/clientes/eliminar/<int:id>')
def eliminar_cliente(id):
    conn=get_db()
    cursor=conn.cursor()
    cursor.execute("DELETE FROM Clientes WHERE id=%s",(id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index_clientes'))

# ==================== CRUD TAREAS ====================
@app.route('/tareas')
def index_tareas():
    conn=get_db()
    cursor=conn.cursor(dictionary=True)
    sql="SELECT t.id, t.nombre, t.asignado_a, t.fecha_entrega, p.nombre AS proyecto, e.nombre AS estado FROM Tareas t JOIN Proyectos p ON t.proyecto_id=p.id JOIN EstadosProyecto e ON t.estado_id=e.id"
    cursor.execute(sql)
    tareas=cursor.fetchall()
    conn.close()
    return render_template('tareas/index.html',tareas=tareas)

@app.route('/tareas/crear',methods=['GET','POST'])
def crear_tarea():
    conn=get_db()
    cursor=conn.cursor(dictionary=True)
    if request.method=='POST':
        proy=request.form['proyecto_id']
        nom=request.form['nombre']
        asig=request.form['asignado_a']
        fec=request.form['fecha_entrega']
        est=request.form['estado_id']
        cursor.execute("INSERT INTO Tareas (proyecto_id,nombre,asignado_a,fecha_entrega,estado_id) VALUES (%s,%s,%s,%s,%s)",(proy,nom,asig,fec,est))
        conn.commit()
        conn.close()
        return redirect(url_for('index_tareas'))
    cursor.execute("SELECT * FROM Proyectos")
    proyectos=cursor.fetchall()
    cursor.execute("SELECT * FROM EstadosProyecto")
    estados=cursor.fetchall()
    conn.close()
    return render_template('tareas/crear.html',proyectos=proyectos,estados=estados)

@app.route('/tareas/editar/<int:id>',methods=['GET','POST'])
def editar_tarea(id):
    conn=get_db()
    cursor=conn.cursor(dictionary=True)
    if request.method=='POST':
        proy=request.form['proyecto_id']
        nom=request.form['nombre']
        asig=request.form['asignado_a']
        fec=request.form['fecha_entrega']
        est=request.form['estado_id']
        sql="UPDATE Tareas SET proyecto_id=%s, nombre=%s, asignado_a=%s, fecha_entrega=%s, estado_id=%s WHERE id=%s"
        cursor.execute(sql,(proy,nom,asig,fec,est,id))
        conn.commit()
        conn.close()
        return redirect(url_for('index_tareas'))
    cursor.execute("SELECT * FROM Tareas WHERE id=%s",(id,))
    tarea=cursor.fetchone()
    cursor.execute("SELECT * FROM Proyectos")
    proyectos=cursor.fetchall()
    cursor.execute("SELECT * FROM EstadosProyecto")
    estados=cursor.fetchall()
    conn.close()
    return render_template('tareas/editar.html',tarea=tarea,proyectos=proyectos,estados=estados)

@app.route('/tareas/eliminar/<int:id>')
def eliminar_tarea(id):
    conn=get_db()
    cursor=conn.cursor()
    cursor.execute("DELETE FROM Tareas WHERE id=%s",(id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index_tareas'))

# ==================== CONSULTAS ====================
@app.route('/consulta1')
def consulta1():
    conn=get_db()
    cursor=conn.cursor(dictionary=True)
    sql="SELECT c.nombre AS cliente, COUNT(p.id) AS total_proyectos FROM Clientes c LEFT JOIN Proyectos p ON c.id=p.cliente_id GROUP BY c.id"
    cursor.execute(sql)
    resultados=cursor.fetchall()
    conn.close()
    return render_template('consulta1.html',resultados=resultados)

@app.route('/consulta2')
def consulta2():
    conn=get_db()
    cursor=conn.cursor(dictionary=True)
    sql="SELECT p.nombre AS proyecto, t.nombre AS tarea, t.asignado_a, t.fecha_entrega, e.nombre AS estado_tarea FROM Tareas t JOIN Proyectos p ON t.proyecto_id=p.id JOIN EstadosProyecto e ON t.estado_id=e.id"
    cursor.execute(sql)
    resultados=cursor.fetchall()
    conn.close()
    return render_template('consulta2.html',resultados=resultados)

if __name__=='__main__':
    app.run(debug=True)