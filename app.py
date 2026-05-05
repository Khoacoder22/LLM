import streamlit as st 

st.set_page_config(layout="wide") 

#title of out app 
st.title("My First Streamlit App")

# subheader
st.subheader("This is a subheader")
blog=""


# sidebar for user input
with st.sidebar:
    st.title('Input your blog detail')
    st.subheader('enter details of the blog')
    
    # blog title
    blog_title = st.text_input("Blog Title")
    
    # key word
    keywords = st.text_input("keywords (comma-separated)")
    
    num_words = st.slider("Number of words", min_value=250, max_value=1000, step=250)   
    
    num_image = st.number_input("Number of images", min_value=1, max_value=5, step=1)
    
    