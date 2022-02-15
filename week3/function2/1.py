import random
movies = [
{
"name": "Usual Suspects", 
"imdb": 7.0,
"category": "Thriller"
},
{
"name": "Hitman",
"imdb": 6.3,
"category": "Action"
},
{
"name": "Dark Knight",
"imdb": 9.0,
"category": "Adventure"
},
{
"name": "The Help",
"imdb": 8.0,
"category": "Drama"
},
{
"name": "The Choice",
"imdb": 6.2,
"category": "Romance"
},
{
"name": "Colonia",
"imdb": 7.4,
"category": "Romance"
},
{
"name": "Love",
"imdb": 6.0,
"category": "Romance"
},
{
"name": "Bride Wars",
"imdb": 5.4,
"category": "Romance"
},
{
"name": "AlphaJet",
"imdb": 3.2,
"category": "War"
},
{
"name": "Ringing Crime",
"imdb": 4.0,
"category": "Crime"
},
{
"name": "Joking muck",
"imdb": 7.2,
"category": "Comedy"
},
{
"name": "What is the name",
"imdb": 9.2,
"category": "Suspense"
},
{
"name": "Detective",
"imdb": 7.0,
"category": "Suspense"
},
{
"name": "Exam",
"imdb": 4.2,
"category": "Thriller"
},
{
"name": "We Two",
"imdb": 7.2,
"category": "Romance"
}
]

def high_than_55(n, im):                                                       #1
    if im >= 5.5:
        return True
    return False

def list_above_55(m):                                                          #2
    for i in range(len(m)): 
        if m[i]["imdb"] > 5.5:
            print (m[i]["name"], m[i]["imdb"], m[i]["category"])

def category_of_f(m, c):                                                       #3
    for i in range(len(m)):
        if m[i]["category"] == c:
            print (m[i]["name"], m[i]["imdb"], m[i]["category"])

def average_IMDB(m):                                                           #4
    cnt = 0
    for i in range(len(m)):
        cnt += m[i]["imdb"]
    return cnt/len(m)

def average_IMDB_and_category(m, c):                                           #5
    cnt = sum1 = 0 
    for i in range(len(m)):
        if m[i]["category"] == c:
            cnt += m[i]["imdb"]
            sum1 +=1
    return cnt/sum1

print(high_than_55(movies[0]["name"], float(movies[0]["imdb"])), '\n\n\n')      #1

list_above_55(movies)                                                           #2
print('\n\n\n')    
category_of_f(movies, "Thriller")                                               #3
print('\n\n\n')
print("Average IMDB is {:0.2f}".format(average_IMDB(movies)), '\n\n\n')         #4

print("Average IMDB of is {:0.2f}".format(average_IMDB_and_category(movies, "Comedy")))     #5



