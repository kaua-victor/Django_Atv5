from django import forms
from .models import Autor, Editora, Livro, Publica

class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = ['nome']

class EditoraForm(forms.ModelForm):
    class Meta:
        model = Editora
        fields = ['nome']

class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        fields = ['ISBN', 'titulo', 'publicacao', 'preco', 'estoque', 'editora', 'autores']
        widgets = {
            'publicacao': forms.DateInput(attrs={'type': 'date'}),
            'autores': forms.CheckboxSelectMultiple(),
        }

class PublicaForm(forms.ModelForm):
    class Meta:
        model = Publica
        fields = ['livro', 'autor']
