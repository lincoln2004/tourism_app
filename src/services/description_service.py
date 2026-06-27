import wikipedia as wk

def describe_location(local):
        
    if not local: return False    
    
    wk.set_lang('pt')
    wk.set_user_agent('turism_app/1.0 (turism_app@demo.com)')

    try:
        temp = wk.summary(local, sentences=5)
        return temp
    except Exception as e:
        print(e)
        return False

