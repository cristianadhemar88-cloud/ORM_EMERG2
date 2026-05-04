from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///products.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Definicion del modelo
class Product(db.Model):
    __tablename__ = "products"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f"<Product(name='{self.name}', price={self.price}, stock={self.stock})>"


# Funcion para inicializar la base de datos
def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creada satisfactoriamente")


# CREATE - Insertar productos
def insert_products():
    with app.app_context():
        product1 = Product(name="Monitor",      price=300.75, stock=15)
        product2 = Product(name="Auriculares",  price=80.40,  stock=40)
        product3 = Product(name="Impresora",    price=250.00, stock=20)

        db.session.add(product1)
        db.session.add(product2)
        db.session.add(product3)
        db.session.commit()
        print("Productos insertados satisfactoriamente")


# READ - Consultar productos
def query_products():
    with app.app_context():
        print("\nTodos los productos:")
        products = Product.query.all()
        for item in products:
            print(item)

        print("\nProductos con precio mayor a 100:")
        filtrados = Product.query.filter(Product.price > 100).all()
        for item in filtrados:
            print(item)

        print("\nObtener un solo producto (id=1):")
        product = Product.query.filter_by(id=1).first()
        if product:
            print(product)
        else:
            print("Producto no encontrado")


# UPDATE - Actualizar un producto
def update_product():
    with app.app_context():
        print("\nActualizacion de un producto:")
        product = Product.query.filter_by(id=1).first()
        if product:
            product.name = "Monitor Curvo"
            product.price = 350.00
            product.stock = 10
            db.session.commit()
            print("Producto actualizado:", product)
        else:
            print("Producto no encontrado")


# DELETE - Eliminar un producto
def delete_product():
    with app.app_context():
        print("\nEliminacion de un producto:")
        product = Product.query.filter_by(id=3).first()
        if product:
            db.session.delete(product)
            db.session.commit()
            print("Producto eliminado satisfactoriamente")
        else:
            print("Producto no encontrado")


if __name__ == "__main__":
    init_db()
    insert_products()
    query_products()
    update_product()
    delete_product()