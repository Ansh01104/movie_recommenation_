import streamlit as st
import pickle
import pandas as pd
import requests
import time

def fetch_poster(movie_id): #it will acess the movie_id 
    """Fetches the poster image URL for a given movie_id using TMDB API."""
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=88b5c3547441106dc87202b2787102e9&language=en-US"
    #url will look into details of particular movie 

    # ✅ Retry-safe approach to prevent connection errors
    for attempt in range(3):  # Try 3 times if API fails
        try:
            response = requests.get(url, timeout=5)  # Timeout avoids hanging requests ensures that if the server doesn’t respond within 5 seconds, the request automatically stops (so your app won’t hang forever).
            response.raise_for_status()  # Raise error if invalid response #If it’s not a success (i.e. not 200 OK), this raises a requests.exceptions.HTTPError.
            data = response.json()  # Information about the poster of particular movie_id stores in JSON format
            return "https://image.tmdb.org/t/p/w500/" + data['poster_path']  # Return full poster path
        except requests.exceptions.RequestException as e: #This handles any kind of network or API error.
            print(f"⚠️ Attempt {attempt+1}: Error fetching poster for {movie_id} — {e}")#prints a warning message
            time.sleep(1) #waits for 1 second before retrying (to avoid flooding the API).

    # If API completely fails, return a placeholder image
    return "https://via.placeholder.com/500x750.png?text=Poster+Not+Available"#If all 3 attempts fail, the loop finishes, and this line returns a fallback image.

#The placeholder ensures your app doesn’t crash and still shows a blank poster with the text “Poster Not Available.”
def recommend(movie):
    movie_index = movies[movies['title']== movie ].index[0]  #look for all vectors and return the index 
    distances = similarity[movie_index]#calculate the distance of movie with other movies (check for similarity)
    movies_list = sorted(list(enumerate(distances)),reverse = True,key=lambda x:x[1])[1:6] #[1:6] we only want top 1 to 5 , excluding 0th as it is own , movie_list provide th ebest movie for recommedation 

    recommend_movies = []
    recommend_movies_poster = [] #it will store the data after fetching the data 


    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id  #it will provide the id , so we can access the id , with the help of API we will get the poster 
        recommend_movies.append(movies.iloc[i[0]].title)

        recommend_movies_poster.append(fetch_poster(movie_id)) #function will be called for each movie_id
        time.sleep(0.3) 
    return recommend_movies , recommend_movies_poster 
    #give 5 movies            # poster_path as per fetching from api of a particular movie 


movies_dict = pickle.load(open('movies_dict.pkl','rb')) #load the model 
similarity = pickle.load(open('similarity.pkl','rb')) #load the model 

movies = pd.DataFrame(movies_dict) #movies are the dictionary 
st.title('Movie Recommender System')

selected_movie_name = st.selectbox('How would you liked it ', movies['title'].values) #create a selectbox

if st.button('Recommed'):
    names, posters = recommend(selected_movie_name)  # give 5 movies

    # ✅ Create 5 columns in a single row
    cols = st.columns(5)

    # ✅ Loop through each column to display movie name and poster
    for i, col in enumerate(cols):
        with col:
            st.text(names[i])
            st.image(posters[i])


   

