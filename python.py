# import streamlit as st
# import time

#python -m streamlit run
# st.sidebar()


# st.text_input('enter name')
# st.number_input('age')
# st.radio('Gender',['male,'])
# st.time_input('time')
# st.file_uploader('choose', type=['.xlsx'])
# st.slider('pick range',1,18,7)
# st.checkbox('type','Regular','Partime')
# st.checkbox('Acknowledge')
# st.button('Data Submited')
# st.balloons()
# st.info('submitted, with warnings')
# st.progress(45)
# st.spinner('working on it...')
# st.error('something went wrong')
# st.exception(NameError('not defined'))
# st.warning('Exception')
# st.sidebar.title('work here')
# st.sidebar.write('sidebar')
# st.sidebar.text('my portfolio')

# if st.button('submit'):
#     with st.spinner('working...'):
#       time.sleep(3)
#     st.success('Completed')



#bmi calculator

# weight = float(input('enter weigth in kg:'))
# height = float(input('enter height in m:'))

# bmi = weight/(height**2)
# print(bmi)

import streamlit as st

weight = st.number_input('enter weigth in kg:')
height = st.number_input('enter height in m:')

if st.button('calculate'):
 
 bmi = weight/(height**2)
 st.write(bmi)




