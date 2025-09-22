PetAmigo scaffold with relative imports. See backend/requirements.txt

### Nota sobre validação de email
Pydantic (quando usa campos EmailStr) tenta importar `email_validator`.
Se ocorrer o erro `ModuleNotFoundError: No module named 'email_validator'`,
instale `email-validator` com `pip install email-validator` ou `pip install -r backend/requirements.txt`.
