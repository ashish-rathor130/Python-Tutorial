
# 'To import library'

# import pandas as pd
# import numpy as np

# 'Create and name a Series'
# 'Create One dimensional data to store any value'

# series1 = pd.Series([1,2,3,4])
# # ex = ['a,','b','c','d']

# # print(series1)

# # 'set the series name'

# # src.name = "Insert name"

# # 'set index name'
# # src.index.name = 'Index name'

# # 'Create a Two Demensional Data Frame'

# # dict = { 
# #     "a" :[ 1,2,3,4],
# #     "b" :[ 2,4,5,7],
# #     "c" :[ 245,45,545,64] 
# #     }
# # df = pd.DataFrame(dict,index = [1,2,3,4])
# # print(df)

# # 'Specify values in DataFrame (arrange by column)'

# # df = pd.DataFrame(
# #         [[1,3,4],
# #         [2,4,5],
# #         [5,49,4]],
# #         index = [1,2,3],
# #         columns = ["a","b","c"]
# # )

# # print(df)

# # 'Read and Write to Excel File'

# # df.to_csv('file.csv')  # to import data in excel 

# # data = pd.read_csv('file.csv')

# # data = pd.read_csv("data.csv",index_col= 0)

# df  = pd.read_csv

# df['Name'.head(10)]
# series1[0]

import pandas as pd
import numpy as np 

# mydic = {
#     "Fruits" : ['Apple',"Banana","Orange","Papaya"],
#     "Quantity":[2,4,5,3],
#     "Price":[259,160,225,279],
# }

# df = pd.DataFrame(mydic,index = [1,2,3,4])
# print(df)

'1. To get the rows from top'

# print(df.head(2))

'2. To get the rows from bottom'

# print(df.tail(3))

'2. To know the numerical specification'

# print(df.describe())

'To import in excel file'

# df.to_csv('newfile.csv')
# df.to_csv('newfile_noindex.csv')

'To read the csv file as a excelfile'

# ashish = pd.read_csv('ashish.csv')
# print(ashish)

# print(ashish['marks'])      # to get the column 
# print(ashish.head(5))        # to get the 5th rows from up  
# print(ashish.tail(6))        # to get the 6th rows from down  
# print(ashish['marks'][0])   # to get the cell 

'To change index'

# ashish.index = ["First","Second","Third","Fourth",'Fifth','Sixth']   #(1st column (S.R No))
# print(ashish)

'To set column'

# ashish.columns = ["first","second","third"]         #(1st row)
# print(ashish)

# df1 = pd.DataFrame(
# [
#     [2,5,5],[5,6,4],[4,2,5]
# ],
# index = ["a","b","c"],
# columns=["l","m","n"]
#             )
# print(df1)

'Function with numpy and pandas numpy is incerease the power ans speed of data analysis'

'to make a series'

# ser = pd.Series(np.random.rand(34))
# print(type(ser))   # it is a series
# print(ser.head(4))

'to make a datafram'

# newdf = pd.DataFrame(np.random.rand(250,5),index = np.arange(250) , columns = ['A','B','C','D','E'])
# print(newdf)
# print(newdf.tail(3))
# newdf['A'][1] = 'ASHISH'  # we change the value
# print(newdf['A'][1])
# print(newdf.dtypes)   # to check the datatype of the columns
# print(newdf.index)
# print(newdf.columns)
# print(newdf.T)    # it can transpose the column into row like matrix
# print(newdf.sort_index(axis=0, ascending=False))    # axis = 0,1  row, column
# print(newdf['A'])
# print(newdf.dtypes)

'to read csv file '

# a = newdf.to_csv('numpyfile.csv')
# print(a)
# b = pd.read_csv('numpyfileclone.csv')
# print(b)
# print(b['class'][3])

# pandas with numpy function
'create a series 1D DataFrame by numpy and pandas'

# ser = pd.DataFrame(np.random.rand(10))  
# print(ser)
# print(type(ser))  # dataframe 

# ser1 = pd.Series([1,2,3,4,5,])
# print(ser1)
# print(type(ser1)) # series 

# 'Create 2D DataFrame'

# df = pd.DataFrame(np.random.rand(10,5),index = np.arange(10),columns = list("ABCDE"))
# print(df)

# 'we can change the element of the DataFrame'
# 'index refferes to a row'
# df.loc[1]["A"] = 1234  # here 1 is row and A is column's element changed
# print(df)

# 'initialization of diff types'
# newdf1 = df.iloc[[1],[1]] 
# newdf2= df.iloc[[2,3],[1,2]] 
# newdf3 = df.iloc[:,[1]] 
# newdf4 = df.iloc[[1],:] 
# print(newdf1)
# print(newdf2)
# print(newdf3)
# print(newdf4)

# 'some print function'

# print(df.index)       # to get all rows
# print(df.columns)     # to get all columns
# print(df.describe)    # to get specification
# print(df.to_numpy())  # to get numpy structure
# print(df.T)           # interchanging the row and columns
# print(df.head(3))     #'printing the 3 rows from upside'
# print(df.tail(2))     #'printing the 2 rows from downside'
# print(df[1][4])       #'printing the cell'

# 'sorting Note : for row (axis = 0) and columns (axis = 1)' 
# newdf =df.sort_index(axis= 0,ascending = False)  # to get decending order of row
# print(newdf)
# newdf =df.sort_index(axis= 1,ascending = False)  # to get decending order of columns
# print(newdf)

# 'copy and views'

# df = pd.DataFrame([
#     [10,20,30,40],
# [20,40,50,20],
# [12,39,29,49]
# ],
# index = [1,2,3]),
# columns = [1,2,3,4]
# print(df)

# newdf = df          # newdf is not newdf it's only a views of df
# newdf[1][1] = 452   # if we change newdf old df is also changed.
# print(df)           

# 'copy in df to create a copy of df'

# newdf = df.copy()   # now newdf is a copy of df
# newdf[1][2] = 294
# print(df)           # now df will not be changed because it's a copy
# print(newdf)        # only newdf will changed

# 'to remove the row and columns in df by drop '

# newdf1 = df.drop(1, axis = 0)     # to remove the row
# print("Original DataFrame\n",df)
# print("New DataFrame\n",newdf1)

# newdf2 = df.drop(2, axis = 1)     # to remove the columns
# print("Original DataFrame\n",df)
# print("New DataFrame\n",newdf2)

# 'for index or column name use loc function otherwise use iloc '

# df = pd.DataFrame(np.random.rand(5,5),index= np.arange(5),columns=[1,2,3,4,5])
# print(df)

# newdf = df.iloc[[1,2],[2,4]]
# newdf1 = df.iloc[1,4]

# newdf2 = df.drop(1,axis=0)  # it can remove the row or columns
# newdf21 = df.drop([1,3],axis=0)  # it can remove the row or columns
# print(newdf2)

# newdf3 = newdf2.reset_index() # reset index with columns
# print(newdf3)
# newdf4 = newdf2.reset_index(drop = True)  # reset index without columns
# print(newdf4)

# df1 = df.isnull()   # if null print true otherwise false
# print(df1)
# df2 = df.notnull()  # if not null print true otherwise false
# print(df2)

# df3 = df.drop(1, axis = 0 , inplace = True ) # modify the original df
# print(df3)

# df[2][2] = 2454
# print(df)
# newdf = df.drop_duplicates(subset = [2],keep = False)
# print(newdf)

# newdf1 = df.shape
# print(newdf1)  # to get the row and col size

# newdf2 = df.info()
# print(newdf2)

# df2 = df.loc[3] = None
# print(df2)
# newdf3 = df.dropna(how = "all",axis =0) # if all elem is non then remove col
# print(newdf3)                           # axis = 0 for row axis = 1 for col

# data = pd.Series(np.random.rand(10),index = np.arange(10))
# print(data)

# newdata = data.memory_usage(deep = True)  # we can get the actual space taken by each col  
# print(newdata)

'astype() is used to cast a python obj to a particular data type'
'create a dataframe'
# d = {'col1':[1,3],
#      'col2':[2,3],
#      'col3':[5,4]}
# df = pd.DataFrame(d)
# print(df)
# print(df.dtypes)

'cast all columns to int32 '

# data1 = df.astype('int32').dtypes
# print(data1)

'cast col1 to int 32 using a dictioary:'
# data2 = df.astype({'col1':'int32'}).dtypes
# print(data2)

'create a series'
# ser = pd.Series([1,2],dtype ='int32')
# print(ser)
# print(ser.astype('int64').dtype)

'convert to catogoray type'
# cat = ser.astype('category')
# print(cat)

'convert to drdered categorical type with custom ordering'

# from pandas.api.types import CategoricalDtype
# cat_dtype = CategoricalDtype(
#     categories= [2,1],ordered = True
# )
# concat = ser.astype(cat_dtype)
# print(concat)

'Create a series of Dates'
# ser_date = pd.Series(pd.date_range('20230102',periods=3))
# print(ser_date)

'create 2D DataFrame'
# dataset = {
#     'Name':["Alam","Rohit",'Bimla','Rahul','Chaman','Vivek','Charu','Ganesh'],
#     'Age': [29,23,35,25,32,38,29,39],
#     'City': ["Indore",'Newdelhi','Rothak','Kolcata','Chennai','Gurugram','Patna','Ghaziabad']
# }
# df = pd.DataFrame(dataset,index = [1,2,3,4,5,6,7,8])
# print(df)
# print(df.loc[0:4,['Name','Age','City']])

'Different type initializing of loc[] function'

# df = pd.DataFrame(
#     [
#         [2,4,5],[5,2,4],[1,3,6]
#     ],
#     index = ['Dog','Cat','Cow'],
#     columns=['Black','White','Brown']
# )

# print(df)

'FIND THE VALUE OR DATA'
'1. Single label returns the row as a series'
# print(df.loc['Dog'])

'2. list of Labels using [[]] returns a DataFrame'
# print(df.loc[['Dog','Cat']])

'3. Single label for row and columns'
# print(df.loc['Dog','Black'])

'4. mentioned both start and stop of the slice are included'
# print(df.loc['Dog':'Cow','Black':'Brown'])

'5. Boolean list with the same length as the row axis'
# print(df.loc[[False,False,True]])

'6. Alignable boolean Series'
# print(df.loc[pd.Series([False,True,False],index = ['Dog','Cat','Cow'])])

'7. index(same behavior as df.reindex)'
# print(df.loc[pd.Index(['Dog','Cat'],name='animal')])

'8. conditional that returns a boolean series with col labels specified'
# print(df.loc[df['Black']>3,['White']])

'9. Callabel that returns a boolean Series'
# print(df.loc[lambda df: df['Black']==8])

'10. set values for all items matching the list of labels'
# df.loc[['Dog','Cat'],['Black']]=50
# print(df)

'11. set value for an entire row'
# df.loc['Dog'] = 30
# print(df)

'12. set the value for an entire col'
# df.loc[:,'Whilte'] = 40
# print(df)

'13. set value for row matching callable conditon'

# df.loc[df['Black']>4] = 0
# print(df)

'14. GETTING VALUES WITH A MULTIINDEX'
'A number of examples using a DataFrame with a multiindex'

# tuples= [
#     ('cobra','mark i'),('cobra','mark ii'),
#     ('sidewinder','mark i'),('sidewinder','mark ii'),
#     ('viper','mark ii'),('viper','mark iii')
# ]
# index1= pd.MultiIndex.from_tuples(tuples)
# values = [[1,2],[2,4],[2,5],
#           [1,5],[6,9],[9,19]]
# newdf = pd.DataFrame(values,columns=['speed','shield'],index = index1)
# print(newdf)

'15. it can take an integer , flating point no ,list, pandas ser, prandas dataframe as argu. to_datetime()'

# df = pd.DataFrame({
#    'year': [2020,2021,2023],
#    'month':[2,3,4],
#    'day' : [1,5,6] 
# })
# print('Old datafram\n',df)
# newdf = pd.to_datetime(df)
# print(newdf)

'16. use of value_counts()'
# index = pd.Index([3,1,4,4,6,3,np.nan])
# print(index.value_counts())

'''with normalize set to true, returns the relative frequency
by divinding all value by the sum of values'''

# s = pd.Series([3,1,2,3,4,np.nan])
# print(s.value_counts(normalize=True))

'inplace = tue makes sure the changes are applied to the original dataset.'
'drop_duplicates() returns a pandas DataFrame with duplicate rows removed'
'there is opt to keep the 1st occurance (record)of duplicate or last'

# df = pd.DataFrame({
#    'year': [2020,2021,2023],
#    'month':[2,3,4],
#    'day' : [1,5,6] 
# })
# df.loc[0]['year'] = 2025
# newdf = df.drop_duplicates(inplace= True)
# print(newdf)

'groupby() is used to group a pandas df by 1 or more col and peroform '
'some maths operation on it'

# newdf = pd.DataFrame({
#    'animal':['rabbit','rabbit','parrot','parrot'],
#    'max speed':[380.,370.,24.,26.]
# })
# print(newdf)
# newdata = newdf.groupby(['animal']).mean()
# print(newdata)

'Hierarchical indexes'
'we can group diff levels of a HI using the level parameter'

# arrays = [['Falcon','Falcon','Parrot','Parrot'],
#           ['captive','wild','captive','wild']]

# index = pd.MultiIndex.from_arrays(arrays,names=('Animal','Type'))
# data1 = pd.DataFrame({
#    'max speed': [390.,350.,30.,20]
# },index = index)
# print(data1)

# print(data1.groupby(level = 0).mean())
# print(data1.groupby(level = 'Type').mean())

'''we can also choose to includ NA in group keys or not by setting 
dropna parameter the default setting is True'''

# l = [[1,2,3],[1,None,4],[2,4,6],[1,3,6]]
# df = pd.DataFrame(l,columns = ["a","b","c"])
# print(df)

# df1 = df.groupby(by=["b"]).sum()
# print(df1)

# df2 = df.groupby(by=["b"],dropna=False).sum()
# print(df2)

# l1 = [["a",2,3],[1,None,4],["b",4.3,6.],["a",3,6]]
# df3 = pd.DataFrame(l1,columns = ["a","b","c"])
# print(df3)
# df4= df3.groupby(by = ['a']).sum()
# print(df4)

'''when using .apply() , use group_keys to include or exclude the
group keys. the group_keys argument default to True (include)'''

# newdf = pd.DataFrame({
#    'animal':['rabbit','rabbit','parrot','parrot'],
#    'max speed':[380.,370.,24.,26.]
# })

# df1 = newdf.groupby(by = ['animal'], group_keys=True).apply(lambda x: x)
# print(df1)

# df2 = newdf.groupby('animal', group_keys=False).apply(lambda x: x)
# print(df2)

# 'merge() is used to mereged 2 pandas df obj or df and a series obj on a comm col (field)'
# 'it return the merged DataFrame'

# data1 = {
#    "Namel":["Ashish","Anurag","Soamya","Shital"],
#    "Age": [12,34,54,24],
#    "City":["Ghazibad","shimla","Punjab","Haryana"]
# }
# df1 = pd.DataFrame(data1)
# data2 = {
#    "Namer":["Ashish","Anurag","Soamya","Shital"],
#    "Age": [12,34,54,24],
#    "City":["Ghazipur","shimla","Punjab","Haryana"]
# }
# df2 = pd.DataFrame(data2)
# print(data1,data2)

'merge df1 and df2 on the lkey and rkey columns'

# data3 = df1.merge(df2,left_on="Namel",right_on = "Namer")
# print(data3)

'''merge dataframes df1 and df2 wih specified left and 
right suffixes appended to any overlapping columns'''

# data3 = df1.merge(df2,left_on="Namel",right_on = "Namer",suffixes=('_left','_right'))
# data4 = df1.merge(df2,left_on="Namel",right_on = "Namer",suffixes=(False,False))
# print(data3)


'Quick example of concate the two dataframe'

import pandas as pd

data1 = {
    "name": ['rohan',"monah","sohan","gunnu"],
    "age" : [20,21,23,32]
}
data2 = {
    "name": ['sivam',"anurag","shbbu","karan"],
    "age" : [23,22,23,30]
}

df1 = pd.DataFrame(data1)
df2 = pd.DataFrame(data2)

'USE OF concat() function to merged to df'
data = [df1,df2]
df4 = pd.concat(data)
print(df4)
