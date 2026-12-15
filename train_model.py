import pickle
from sklearn.datasets import load_iris
from sklearn.liner_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

#Load dataset
iris=load_iris()
X=iris.data
y=irirs.target

# Split dataset
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)

#Creat and train model
model=LogisticRegression(max_iter=200)
model.fit(X_train,y_train)

#Evaluate model
predictions=model.predict(X_test)
accuracy=accuracy_scor(Y_test,predictions)

print("Model Accurancy:",accurancy)

#Save modelwith open("iris_model.pkl","wb")as file:
pickle.dumb(model,file)
print("Model saved successfully!")
