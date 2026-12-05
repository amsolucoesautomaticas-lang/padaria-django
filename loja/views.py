from django.shortcuts import render
from django import forms
from .models import Produto, Pedido


class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['cliente', 'telefone', 'produto', 'quantidade', 'horario_retirada']
        widgets = {'horario_retirada': forms.TimeInput(attrs={'type': 'time'})}


def inicio(request):
    return render(request, 'loja/inicio.html')


def produtos(request):
    lista = Produto.objects.all()
    return render(request, 'loja/produtos.html', {'produtos': lista})


def encomendar(request):
    mensagem = ''
    if request.method == 'POST':
        form = PedidoForm(request.POST)
        if form.is_valid():
            form.save()
            mensagem = 'Pedido feito! É só passar no horário escolhido para retirar.'
            form = PedidoForm()
    else:
        form = PedidoForm()
    return render(request, 'loja/encomendar.html', {'form': form, 'mensagem': mensagem})
