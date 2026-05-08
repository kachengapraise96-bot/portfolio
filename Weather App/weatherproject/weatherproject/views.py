from django.shortcuts import render,httpResponse
import requests
import datetime

def home(request):
    
    if'city' in request.POST:
        city = request.POST['city']
    else:
        city='indore'
        
    url = 'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=95c9c6eab75d0973649ff78be209'   
    PARAMS = {'units': 'metric'}
    API_KEY ='AIzaSyABBQnPSEqc_558ImuyoInT6CWVQRUi8'
    SEARCH_ENGINE_ID = '26cd83dd9c4724988'
    
    data= requests.get(url,PARAMS).json()
    
    description = data['weather'][0]['description']
    description = data['weather'][0]['description']
    temp_min= data['main']['temp_min']
    
    day=datetime.date.today()
    
    
    return render(request,'weatherapp/index.html', {'description':description,'icon':icon,'temp':temp,'day':day,'city':icon,'temp',:temp,'day':day,'city':city})

    except:
        exception_occured=True
        messages.error(request,'entered data is not available to API')
        day=datetime.date.today()

        return render(request,'weatherapp/index.html',{'description':description,'icon':icon,'temp':temp'day'})

        except:
            exception_occured=True
            messages.error(request,'entered data is not available to API')
            day=datetime.date.today()
            day=datetime.date.today()

            return render(request,'weatherapp/index.html',{'description':'clear sky,icon:'01d','temp':25,'day':day,'city':'indore',exception_oc})