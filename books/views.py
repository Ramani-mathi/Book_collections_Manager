from django.shortcuts import render,redirect,HttpResponse
from pymongo import MongoClient
from bson import ObjectId

con = MongoClient("mongodb://localhost:27017")

db = con['book_manager']

col = db['books']


# Create your views here.

def book_form(request):
    if request.method == "POST":
        author = request.POST['book_author']
        title = request.POST['book_title']
        category = request.POST['book_category']
        year = request.POST['book_year']
        
        book_details = col.insert_one({'bookauthor': author,
                         'booktitle':title,
                         'bookcategory':category,
                         'bookyear':year
                         })
        return redirect('read-book')
    return render(request,'book_form.html')

def read_book(request):
    readbook = list(col.find())
    for i in readbook:
        i['id'] = str(i['_id'])
    print(i['id'])
    return render(request,'read_book.html',{'bookdetails': readbook})

def update_book(request,id):
    if request.method == "POST":
        btitle = request.POST['book_title']
        bauthor = request.POST['book_author']
        bcategory = request.POST['book_category']
        byear = request.POST['book_year']
        col.update_one({"_id": ObjectId(id)},
                       {'$set': {'booktitle': btitle,
                                 'bookauthor': bauthor,
                                 'bookcategory': bcategory,
                                 'bookyear': byear}})
        return redirect('read-book')
    b_details = col.find_one({"_id": ObjectId(id)})
    return render(request,'update_book.html',{'details': b_details})


def delete_book(request,id):
    col.delete_one({"_id": ObjectId(id)})
    return redirect('read-book')

