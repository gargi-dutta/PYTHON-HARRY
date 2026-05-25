'''Write a program to create a dictionary of Hindi words with values
 as their English translation. Provide user with an option to look it up!'''

Hindi_English_DIC = {
    'नमस्ते': 'Hello',    
    'धन्यवाद': 'Thank you',
    'कृपया': 'Please',
    'माफ़ करें': 'Sorry',
    'हाँ': 'Yes',
}
Hindi_English_DICs = input("Enter a Hindi word to get its English translation: ")
print(Hindi_English_DIC[Hindi_English_DICs])