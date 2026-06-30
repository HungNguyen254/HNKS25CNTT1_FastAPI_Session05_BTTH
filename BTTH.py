products = [

    {"id": 1, "name": "Keyboard", "price": 500000},

    {"id": 2, "name": "Mouse", "price": 300000}
]
from fastapi import FastAPI,status,HTTPException
from pydantic import BaseModel
app = FastAPI()
class Product(BaseModel):
    id : int
    name : str
    price : int
@app.post('/product/add',status_code=status.HTTP_201_CREATED)
def add_product(create_new : Product):
    if create_new.name == '':
        raise HTTPException(status_code= 404,detail='name không được rỗng')
    if create_new.price < 0:
        raise HTTPException (status_code= 404,
            detail='price phải lớn hơn 0')
    products.append(create_new.model_dump())
    return {'message':'Tao thanh cong'}
@app.get('/product/read')
def show_product():
    return products
@app.delete('/products/{product_id}')
def delete_product(product_id : int):
    flag = False
    for i,n in enumerate(products):
        if n['id'] == product_id:
            flag = True
            products.pop(i)
            return {'message':'Complete delete'}
    if flag == False:
        return {'message':'ERROR:item not found'}
    