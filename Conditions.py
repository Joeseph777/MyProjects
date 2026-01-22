def NameCond(Name):
    return Name!=None and 20>=len(Name)>=3
def EmailCond(Email):
    if not Email or not isinstance(Email, str):
        return False
    
    Email = Email.strip()
    
    if '@' not in Email:
        return False
    if Email.count('@') != 1: 
        return False
    
    parts = Email.split('@')
    if len(parts) != 2:
        return False
    
    local_part, domain = parts
    
    if not local_part or not domain:
        return False
    if '.' not in domain:  
        return False
    
    return True
def PhoneNumberCond(PhoneNumber):
    if not PhoneNumber: 
        return False
    
    PhoneNumber = PhoneNumber.strip()
    
    PhoneNumber = PhoneNumber.replace(' ', '')
    
    
    return len(PhoneNumber) == 8 and PhoneNumber.isdigit()
def ContactExists(ContactList, Name, Email, PhoneNumber):
    for contact in ContactList:
        if (contact['nom'].strip().upper() == Name.strip().upper() and
            contact['email'].strip().upper() == Email.strip().upper() and
            contact['number'].strip() == PhoneNumber.strip()):
            return True
    return False