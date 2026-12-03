import streamlit as st

st.set_page_config("Body Management")
st.title("Body Management")
st.write("筋トレ・有酸素運動を管理するアプリ")



st.subheader("トレーニング内容")

training_type = st.radio( "運動の種類を選択" , ("筋トレ", "有酸素運動") , horizontal=True )

if training_type == "筋トレ":
      traning_date = st.date_input( "トレーニング日" )
      exercise = st.selectbox("種目を選択",("ベンチプレス" , "ダンベルプレス" , "ペックフライ" , "チェストプレス" , "ショルダープレス" , "ラットプルダウン" , "シーテッドロウ" , "スクワット" ,"レッグプレス" , "レッグエクステンション" , "レッグカール" , "ヒップアダクション（内）" , "ヒップアブダクション（外）"))
      weight = st.number_input( "重量（kg)" , min_value=0.0 , value=20.0 , step=2.5)
      reps = st.number_input( "回数" , min_value=1 , value=10,  step=1 )
      sets = st.number_input( "セット数" , min_value=1 , value=3 , step=1 )

elif training_type == "有酸素運動":
        traning_date = st.date_input( "トレーニング日" )
        cardio_type = st.selectbox( "運動の種類" , ("ランニング", "ウォーキング", "自転車", "その他"))
        duration = st.number_input("運動時間（分）", min_value=1, value=30)
        distance = st.number_input("距離（km）", min_value=0.0, value=3.0)
        calories = st.number_input("消費カロリー（kcal）", min_value=0, value=200)

if "training_records" not in st.session_state:
        st.session_state.training_records = []

if st.button("記録する"):

       if training_type == "筋トレ":
          record = { "日付" : traning_date , "種類": "筋トレ" , "種目": exercise , "重量": weight , "回数": reps , "セット数": sets }

          st.session_state.training_records.append(record) 

       elif training_type == "有酸素運動":

            record = { "日付": traning_date , "種類": "有酸素運動" , "種目": cardio_type , "時間": duration , "距離": distance , "消費カロリー": calories}

            st.session_state.training_records.append(record)

       st.success("記録しました！")
       st.subheader("トレーニング記録一覧")

records = st.session_state.training_records

dates = sorted( set (record["日付"] for record in records) , reverse=True)

for day in dates:
        st.write("###", day)

        daily_records = [ (index, record) for index, record in enumerate(records) if record["日付"] == day ]

        for index, record in daily_records:
            col1, col2 = st.columns([4, 1])

            with col1:
                if record["種類"] == "筋トレ":
                    st.write( record["種目"] , record["重量"], "kg /" , record["回数"], "回 /" , record["セット数"], "セット" )

                elif record["種類"] == "有酸素運動":
                    st.write( record["種目"] , record["時間"], "分 /" , record["距離"], "km /" , record["消費カロリー"] , "kcal")
            
            with col2:
                if st.button("削除", key=f"delete_{index}"):
                    st.session_state.training_records.pop(index)
                    st.rerun()