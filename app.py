from fask import Flask
app=Flask(_name_)
@app.route('/')
def home():
return "Welcome to Cloud Computing"
if__name__=='__main__':
app.run(host='0.0.0.0',port=5000)
