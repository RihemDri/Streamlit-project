import streamlit as st
st.title("BMI Calculator")
st.write("calculate your BMI")
weight = st.number_input("Enter your wright in kg")
status = st.radio('Select your height format: ', ('cms', 'meters', 'feet'))
if status == 'cms':
  height = st.number_input('Centimeters', min_value=0.0)
  if height > 0:
    bmi = weight / ((height / 100) ** 2)

elif status == 'meters':
  height = st.number_input('Meters', min_value=0.0)
  if height > 0:
    bmi = weight / (height ** 2)

else: # feet
  height = st.number_input('Feet', min_value=0.0)
  if height > 0:
    bmi = weight / ((height / 3.28) ** 2)

if st.button('Calculate BMI'):
  if bmi is not None:
    st.text(f"Your BMI Index is {bmi:.2f}")

    if bmi < 16:
      st.error("Extremely Underweight")
    elif bmi < 18.5:
      st.warning("Underweight")
    elif bmi < 25:
      st.success("Healthy")
    elif bmi < 30:
      st.warning("Overweight")
    else:
      st.error("Extremely Overweight")
  else:
    st.warning("Please enter valid weight and height before calculating BMI.")


