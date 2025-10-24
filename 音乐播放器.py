import streamlit as st
st.title('🎵简易音乐播放器')
music=[
    {
    'title':'New boy',
    'url':'https://music.163.com/song/media/outer/url?id=1857630559.mp3',
    'photo':'http://p2.music.126.net/KkrcSwKbRsd8GuaOHILlxA==/109951166077317301.jpg?param=250y250',
    'songer':'房东的猫',
    'time':'4.15min'
     },
    
    {
    'title':'绽放',
    'url':'https://music.163.com/song/media/outer/url?id=2025186889.mp3',
    'photo':'http://p2.music.126.net/Ws93IUrJGR_lK-QEsdKTWw==/109951168408373477.jpg?param=250y250',
    'songer':'郑润泽',
    'time':'3.28min'
     },
    
    {
    'title':'你曾是少年',
    'url':'https://music.163.com/song/media/outer/url?id=1368371706.mp3',
    'photo':'http://p1.music.126.net/qXoj3GTwWWtDDETq72oovQ==/109951164107576105.jpg?param=250y250',
    'songer':'焦迈奇',
    'time':'4.34min'
    }
    
]
if 'ind'not in st.session_state:
    st.session_state['ind']=0

def nextImg():
    st.session_state['ind']=(st.session_state['ind']+1)% len(music)
def prevImg():
    st.session_state['ind']=(st.session_state['ind']-1)% len(music)
    
a1,a2=st.columns(2)
with a1:
    st.image(music[st.session_state['ind']]['photo'])


with a2:
    st.title(music[st.session_state['ind']]['title'])
    st.subheader(music[st.session_state['ind']]['songer'])
    st.text(music[st.session_state['ind']]['time'])
    st.audio(music[st.session_state['ind']]['url'],autoplay=True)
    

c1,c2=st.columns(2)
with c1:
    st.button('上一首',on_click=prevImg,use_container_width=True)

with c2:
    st.button('下一首',on_click=nextImg,use_container_width=True)    
