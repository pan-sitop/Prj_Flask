from flask import Flask,render_template,request,redirect,url_for
import mysql.connector

app=Flask(__name__)

def get_db():
    return mysql.connector.connect(host='localhost',user='root',password='',database='bd_proyecto_oficial')

@app.route('/')
def index():
    conn=get_db()
    cursor=conn.cursor(dictionary=True)
    sql="SELECT p.id, p.nombre, p.descripcion, c.nombre AS cliente, e.nombre AS estado FROM Proyectos p JOIN Clientes c ON p.cliente_id=c.id JOIN EstadosProyecto e ON p.estado_id=e.id"
    cursor.execute(sql)
    proyectos=cursor.fetchall()
    conn.close()
    return render_template('index.html',proyectos=proyectos)

@app.route('/crear',methods=['GET','POST'])
def crear():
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
        return redirect(url_for('index'))
    cursor.execute("SELECT * FROM Clientes")
    clientes=cursor.fetchall()
    cursor.execute("SELECT * FROM EstadosProyecto")
    estados=cursor.fetchall()
    conn.close()
    return render_template('crear.html',clientes=clientes,estados=estados)

@app.route('/editar/<int:id>',methods=['GET','POST'])
def editar(id):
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
        return redirect(url_for('index'))
    cursor.execute("SELECT * FROM Proyectos WHERE id=%s",(id,))
    proyecto=cursor.fetchone()
    cursor.execute("SELECT * FROM Clientes")
    clientes=cursor.fetchall()
    cursor.execute("SELECT * FROM EstadosProyecto")
    estados=cursor.fetchall()
    conn.close()
    return render_template('editar.html',proyecto=proyecto,clientes=clientes,estados=estados)

@app.route('/eliminar/<int:id>')
def eliminar(id):
    conn=get_db()
    cursor=conn.cursor()
    cursor.execute("DELETE FROM Proyectos WHERE id=%s",(id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/crear_cliente',methods=['GET','POST'])
def crear_cliente():
    if request.method=='POST':
        nom=request.form['nombre']
        cont=request.form['contacto']
        conn=get_db()
        cursor=conn.cursor()
        cursor.execute("INSERT INTO Clientes (nombre,contacto) VALUES (%s,%s)",(nom,cont))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('crear_cliente.html')

@app.route('/crear_tarea',methods=['GET','POST'])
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
        return redirect(url_for('consulta2'))
    cursor.execute("SELECT * FROM Proyectos")
    proyectos=cursor.fetchall()
    cursor.execute("SELECT * FROM EstadosProyecto")
    estados=cursor.fetchall()
    conn.close()
    return render_template('crear_tarea.html',proyectos=proyectos,estados=estados)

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