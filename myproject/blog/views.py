from datetime import date
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from .models import Autor, Editora, Livro, Publica
from .forms import AutorForm, EditoraForm, LivroForm, PublicaForm

# Create your views here.

def welcome(request):
    return HttpResponse("Bem vindo ao meu blog!")

def eco(request, texto):
    return HttpResponse(f"Você digitou: {texto}")

def info(request):
    data = {"disciplina": "RAD", "framework": "Django", "semestre": "2025.2"}
    return JsonResponse(data)

def home(request):
    contexto = {
        "nome": "kaua",
        "now": date.today(), 
        "is_logged_in": True,
        "age": 20,
        "role": "user",
        "produtos": [
            {"nome": "Banana", "preco": 1.50},
            {"nome": "Maçã", "preco": 2.00},
            {"nome": "Uva", "preco": 1.00}
        ]
        }
    return render(request, "blog/home.html", contexto)

def mult(request, num):
    
    return render(request, "blog/numero.html", {"num":int(num)*2})

def contato(request, phone):
        context = {
            "phone": phone
        }
        return render(request, "blog/contato.html", context)

def about(request):
    return render(request, "blog/about.html")

def autor_list(request):
    autores = Autor.objects.all()
    return render(request, 'blog/autor_list.html', {'autores': autores})

def autor_create(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('autor_list')
    else:
        form = AutorForm()
    return render(request, 'blog/autor_form.html', {'form': form, 'acao': 'Cadastrar'})

def autor_update(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    if request.method == 'POST':
        form = AutorForm(request.POST, instance=autor)
        if form.is_valid():
            form.save()
            return redirect('autor_list')
    else:
        form = AutorForm(instance=autor)
    return render(request, 'blog/autor_form.html', {'form': form, 'acao': 'Editar'})

def autor_delete(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    autor.delete()
    return redirect('autor_list')

# ========== CRUD de Editora ==========

def editora_list(request):
    editoras = Editora.objects.all()
    return render(request, 'blog/editora_list.html', {'editoras': editoras})

def editora_create(request):
    if request.method == 'POST':
        form = EditoraForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('editora_list')
    else:
        form = EditoraForm()
    return render(request, 'blog/editora_form.html', {'form': form, 'acao': 'Cadastrar'})

def editora_update(request, pk):
    editora = get_object_or_404(Editora, pk=pk)
    if request.method == 'POST':
        form = EditoraForm(request.POST, instance=editora)
        if form.is_valid():
            form.save()
            return redirect('editora_list')
    else:
        form = EditoraForm(instance=editora)
    return render(request, 'blog/editora_form.html', {'form': form, 'acao': 'Editar'})

def editora_delete(request, pk):
    editora = get_object_or_404(Editora, pk=pk)
    editora.delete()
    return redirect('editora_list')

# ========== CRUD de Livro ==========

def livro_list(request):
    livros = Livro.objects.all()
    return render(request, 'blog/livro_list.html', {'livros': livros})

def livro_create(request):
    if request.method == 'POST':
        form = LivroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('livro_list')
    else:
        form = LivroForm()
    return render(request, 'blog/livro_form.html', {'form': form, 'acao': 'Cadastrar'})

def livro_update(request, pk):
    livro = get_object_or_404(Livro, pk=pk)
    if request.method == 'POST':
        form = LivroForm(request.POST, instance=livro)
        if form.is_valid():
            form.save()
            return redirect('livro_list')
    else:
        form = LivroForm(instance=livro)
    return render(request, 'blog/livro_form.html', {'form': form, 'acao': 'Editar'})

def livro_delete(request, pk):
    livro = get_object_or_404(Livro, pk=pk)
    livro.delete()
    return redirect('livro_list')

# ========== CRUD de Publica ==========

def publica_list(request):
    publicacoes = Publica.objects.all()
    return render(request, 'blog/publica_list.html', {'publicacoes': publicacoes})

def publica_create(request):
    if request.method == 'POST':
        form = PublicaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('publica_list')
    else:
        form = PublicaForm()
    return render(request, 'blog/publica_form.html', {'form': form, 'acao': 'Cadastrar'})

def publica_update(request, pk):
    publica = get_object_or_404(Publica, pk=pk)
    if request.method == 'POST':
        form = PublicaForm(request.POST, instance=publica)
        if form.is_valid():
            form.save()
            return redirect('publica_list')
    else:
        form = PublicaForm(instance=publica)
    return render(request, 'blog/publica_form.html', {'form': form, 'acao': 'Editar'})

def publica_delete(request, pk):
    publica = get_object_or_404(Publica, pk=pk)
    publica.delete()
    return redirect('publica_list')