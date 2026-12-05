from django.shortcuts import render , get_object_or_404
from .forms import UserRegistrationForm
from django.contrib import messages
from .models import UserRegistrationModel , image_uoload
from django.conf import settings
import os
import numpy as np

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import  load_img, img_to_array

from sklearn.metrics import  accuracy_score
import pandas as pd
import tensorflow as tf
import matplotlib.pyplot as plt

from tensorflow.keras.utils import to_categorical
from tensorflow.keras.preprocessing.image import  load_img, img_to_array
from tensorflow.keras.preprocessing.image import ImageDataGenerator

from sklearn.metrics import classification_report, log_loss, accuracy_score
from sklearn.model_selection import train_test_split

# Create your views here.

def UserRegisterActions(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            print('Data is Valid')
            form.save()
            messages.success(request, 'You have been successfully registered')
            form = UserRegistrationForm()
            return render(request, 'UserRegistrations.html', {'form': form})
        else:
            messages.success(request, 'Email or Mobile Already Existed')
            print("Invalid form")
    else:
        form = UserRegistrationForm()
    return render(request, 'UserRegistrations.html', {'form': form})


def UserLoginCheck(request):
    if request.method == "POST":
        loginid = request.POST.get('loginid')
        pswd = request.POST.get('pswd')
        print("Login ID = ", loginid, ' Password = ', pswd)
        try:
            check = UserRegistrationModel.objects.get(loginid=loginid, password=pswd)
            status = check.status
            print('Status is = ', status)
            if status == "activated":
                request.session['id'] = check.id
                request.session['loggeduser'] = check.name
                request.session['loginid'] = loginid
                request.session['email'] = check.email
                print("User id At", check.id, status)
                return render(request, 'users/UserHomePage.html', {})
            else:
                messages.success(request, 'Your Account Not at activated')
                return render(request, 'UserLogin.html')
        except Exception as e:
            print('Exception is ', str(e))
            pass
        messages.success(request, 'Invalid Login id and password')
    return render(request, 'UserLogin.html', {})

def UserHome(request):
    return render(request, 'users/UserHomePage.html', {})



def traning(request):
   
   
    directory = os.path.join(settings.MEDIA_ROOT, "data")
    Name=[]
    for file in os.listdir(directory):
      Name+=[file]
      print(Name)
    print(len(Name))
    N=[]
    for i in range(len(Name)):
        N+=[i]
    
    normal_mapping=dict(zip(Name,N)) 
    reverse_mapping=dict(zip(N,Name)) 

  
     
    dataset=[]
    testset=[]
    count=0
    for file in os.listdir(directory):
     path=os.path.join(directory,file)
     t=0
     for im in os.listdir(path):
        image=load_img(os.path.join(path,im), grayscale=False, color_mode='rgb', target_size=(100,100))
        image=img_to_array(image)
        image=image/255.0
        if t<80:
            dataset.append([image,count])
        else:
            testset.append([image,count])
        t+=1
     count=count+1
     
    data,labels0=zip(*dataset)
    
    test,tlabels0=zip(*testset)
    labels1=to_categorical(labels0)
    data=np.array(data)
    labels=np.array(labels1)
    tlabels1=to_categorical(tlabels0)
    
    test=np.array(test)
    tlabels=np.array(tlabels1)
    data2=data.reshape(-1,100,100,3)
    test2=test.reshape(-1,100,100,3)
    
    trainx,testx,trainy,testy=train_test_split(data,labels,test_size=0.2,random_state=44)
    
    datagen = ImageDataGenerator(horizontal_flip=True,vertical_flip=True,rotation_range=20,zoom_range=0.2,
                        width_shift_range=0.2,height_shift_range=0.2,shear_range=0.1,fill_mode="nearest")
    
    pretrained_model3 = tf.keras.applications.DenseNet201(input_shape=(100,100,3),include_top=False,weights='imagenet',pooling='avg')
    pretrained_model3.trainable = False
    
    inputs3 = pretrained_model3.input
    x3 = tf.keras.layers.Dense(128, activation='relu')(pretrained_model3.output)
    outputs3 = tf.keras.layers.Dense(11, activation='softmax')(x3)
    model = tf.keras.Model(inputs=inputs3, outputs=outputs3)
    
    model.compile(optimizer='adam',loss='categorical_crossentropy',metrics=['accuracy'])
    his=model.fit(datagen.flow(trainx,trainy,batch_size=32),validation_data=(testx,testy),epochs=60)
    
    # model.save('my_model')
    y_pred=model.predict(testx)
    
    pred=np.argmax(y_pred,axis=1)
    ground = np.argmax(testy,axis=1)
    print(classification_report(ground,pred))
    
    get_acc = his.history['accuracy']
    value_acc = his.history['val_accuracy']
    get_loss = his.history['loss']
    validation_loss = his.history['val_loss']

    epochs = range(len(get_acc))
    plt.plot(epochs, get_acc, 'r', label='Accuracy of Training data')
    plt.plot(epochs, value_acc, 'b', label='Accuracy of Validation data')
    plt.title('Training vs validation accuracy')
    plt.legend(loc=0)
    plt.figure()
    plt.show()
    
    epochs = range(len(get_loss))
    plt.plot(epochs, get_loss, 'r', label='Loss of Training data')
    plt.plot(epochs, validation_loss, 'b', label='Loss of Validation data')
    plt.title('Training vs validation loss')
    plt.legend(loc=0)
    plt.figure()
    plt.show()
    
    print("done")
    return render(request , "users/result.html" ,  {'a':get_acc[:-1] , 'b':get_loss[:-1]})   





# def classification(request):
    
#     saved_image=None
#     a =None
#     if request.method == "POST":
#         imag = request.FILES.get('img')
#         print(imag)
#         if imag:
#             # Save the uploaded image
#             image_instance = image_uoload.objects.create(image=imag)
#             print('Image saved successfully')
#             image_id = image_instance.id
#             saved_image = get_object_or_404(image_uoload, pk=image_id)
#             print('Final path is:', saved_image)
#             saved_image=saved_image      
#             path=os.path.join(settings.MEDIA_ROOT , 'my_model')
#             model = load_model(path)
#             image =load_img(saved_image.image.path, target_size=(100 , 100))
#             image=img_to_array(image) 
#             image=image/255.0

#             prediction_image=np.array(image)

#             prediction_image= np.expand_dims(image, axis=0)

#             prediction=model.predict(prediction_image)

#             value=np.argmax(prediction)
#             re={0: 'Auxerrois', 1: 'Cabernet Franc', 2: 'Cabernet Sauvignon', 3: 'Chardonnay', 
#                   4: 'Merlot', 5: 'Muller Thurgau', 6: 'Pinot Noir', 7: 'Riesling', 8: 'Sauvignon Blanc',
#                   9: 'Syrah', 10: 'Tempranillo'}
#             move_name=re[value]
#             saved_image_path = '/media/' + os.path.basename(saved_image.image.path)

#             a="Prediction is {}.".format(move_name)
#             image_uoload.objects.get(pk=image_id).delete()
#         else:
#             print('Image path is empty ')
#     return render(request , 'users/prediction.html' , { 'saved_images' :saved_image_path,'a':a})





def predict_wine(request):
    saved_image_path = None
    prediction_result = None

    if request.method == "POST":
        imag = request.FILES.get('img')
        if imag:
            # Save the uploaded image
            image_instance = image_uoload.objects.create(image=imag)
            image_id = image_instance.id

            try:
                # Load the saved image
                saved_image = get_object_or_404(image_uoload, pk=image_id)

                # Load the model
                path = os.path.join(settings.MEDIA_ROOT, 'my_model')
                model = load_model(path)

                # Preprocess the image
                image = load_img(saved_image.image.path, target_size=(100, 100))
                image = img_to_array(image)
                image = image / 255.0
                prediction_image = np.expand_dims(image, axis=0)

                # Make prediction
                prediction = model.predict(prediction_image)
                value = np.argmax(prediction)
                wine_labels = {0: 'Auxerrois', 1: 'Cabernet Franc', 2: 'Cabernet Sauvignon', 3: 'Chardonnay', 
                               4: 'Merlot', 5: 'Muller Thurgau', 6: 'Pinot Noir', 7: 'Riesling', 8: 'Sauvignon Blanc',
                               9: 'Syrah', 10: 'Tempranillo'}
                predicted_wine = wine_labels.get(value, "Unknown")

                # Get the path of the saved image
                # saved_image_path = '/media/' + os.path.basename(saved_image.image.path)
                saved_image_path =os.path.join( os.path.join(settings.MEDIA_ROOT , 'media') , os.path.basename(saved_image.image.path))
                print("the path is;",saved_image_path)

                # Set the prediction result
                prediction_result = "Prediction is {}.".format(predicted_wine)

                # Delete the uploaded image from the database
                saved_image.delete()
                print(prediction_result)
            except Exception as e:
                # Handle any errors gracefully
                print("An error occurred:", e)
                prediction_result = "An error occurred during prediction."
        else:
            print('Image path is empty')

    return render(request, 'users/prediction.html', {'saved_image': saved_image_path, 'prediction_result': prediction_result})
