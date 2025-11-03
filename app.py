import streamlit as st
import pickle
import pandas as pd

def recommend(movie):
    movie_index = movies[movies['title']== movie ].index[0]  #look for all vectors and return the index 
    distances = similarity[movie_index]#calculate the distance of movie with other movies (check for similarity)
    movies_list = sorted(list(enumerate(distances)),reverse = True,key=lambda x:x[1])[1:6] #[1:6] we only want top 1 to 5 , excluding 0th as it is own , movie_list provide th ebest movie for recommedation 

    recommend_movies = []
    for i in movies_list:
        recommend_movies.append(movies.iloc[i[0]].title)
    return recommend_movies #give 5 movies 


movies_dict = pickle.load(open('movies_dict.pkl','rb')) #load the model 
similarity = pickle.load(open('similarity.pkl','rb')) #load the model 

movies = pd.DataFrame(movies_dict) #movies are the dictionary 
st.title('Movie Recommender System')

selected_movie_name = st.selectbox('How would you liked it ', movies['title'].values) #create a selectbox

if st.button('Recommed'):
    recommedations = recommend(selected_movie_name)
    for i in recommedations:
        st.write(i)

