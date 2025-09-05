my_dict={
    "Name":"Raj",
    "Age":25,
    "City":"Mumbai"
    
}

print(my_dict)

# add
my_dict={
    "Fruites":['Banana','Apple'],'Category' :'Fruit'
}
my_dict['Price']=100
print(my_dict)

#update

my_dict['Category']='Vegetable'
print(my_dict)

#delete

del my_dict['Price']
print(my_dict)

# get

print(my_dict.get('Fruits'))
print(my_dict.get('Price', 'Not Found'))

#loops

profiles={
    'name':'raj','age':'100','city':'mumbai'
}

for key in profiles.values():
    print(key)
    
    

    
    

