# import pandas as pd
# data = {'Name':['Alice','Bob','Charlie'],'Age':[25,30,35]}
# print(type(data))
# df = pd.Dataframe(data)

# print(df)

# import pandas as pd
# df = pd.read_csv(c:\Users\subha\Downloads\iris.csv)
# print(df.head())
# df_iris = pd.read_csv(c:\Users\subha\Downloads\iris.csv)
# print(df_iris.tail())
import pandas as pd
student_register = pd.DataFrame()
student_register['Name'] = ['Abhi','Smriti','Akash','Roshni']
student_register['Age'] = [19,21,25,18]
student_register['student'] = [True,False,True,False]
 
print(student_register)



print('Shape:')
print(student_register.shape)
print('--------------------------')

print('Info:')
print(student_register.info())
print('----------------------------------')
print('correleation:')
print("student_register.corr()")









