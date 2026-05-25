'''FILL IN A LETTER TEMPLETE GIVEN BELOW WITH NAME & DATE'''
# letter  =   '''
#             Dear <|Name|>,
#             You are selected!
#             <|Date|>
#             ''' 

'''ANSWER'''
letter  ='''Dear <|Name|>,
            You are selected! 
            <|Date|>'''
print(letter.replace("<|Name|>","Gargi").replace("<|Date|>","2nd March 2005"))