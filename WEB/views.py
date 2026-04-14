from django.shortcuts import render, get_object_or_404, redirect
from .models import Dados, Entry
from .forms import DadoForm, EntryForm
from django.http import HttpResponseRedirect, Http404, HttpResponse
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.template.loader import render_to_string
from weasyprint import HTML



def index(request):
    return render(request, 'WEB/index.html')


@login_required
def dados(request):
    dados_list = Dados.objects.filter(owner=request.user).order_by('data_added')
    paginator = Paginator(dados_list, 5)  # define 5 itens por página
    page_number = request.GET.get('page') #pega o numero da página atual
    dados = paginator.get_page(page_number)

    context = {'dados': dados}
    return render(request, 'WEB/dados.html', context)


@login_required
def dado(request, dado_id):
    dado=Dados.objects.get(id=dado_id)

    #Garante que o assunto pertence ao usuári atual

    if dado.owner!=request.user:
        raise Http404
    entries=dado.entry_set.order_by('-data_added')
    context={'dado': dado, 'entries':entries}
    return render(request, 'WEB/dado.html', context)

@login_required
def new_dado(request):
    if request.method!='POST':
        #Nenhum dado submetido, cria um formulário em branco
        form=DadoForm()

    else:
        #Dados de POST submetidos; processa os dados

        form=DadoForm(request.POST)
        if form.is_valid():
            new_dado=form.save(commit=False)
            new_dado.owner=request.user
            new_dado.save()
            return HttpResponseRedirect(reverse('dados'))
        
    context={'form': form}
    return render(request, 'WEB/new_dado.html', context)


@login_required
def new_entry(request, dado_id):
    dado=Dados.objects.get(id=dado_id)

    if dado.owner!=request.user:
        raise Http404

    if request.method!='POST':
        form=EntryForm()

    else:

        form=EntryForm(data=request.POST)

        if form.is_valid():
            new_entry=form.save(commit=False)
            new_entry.dados=dado
            new_entry.save()

            return HttpResponseRedirect(reverse('dado', args=[dado_id]))

    context={'dado': dado, 'form': form}

    return render(request, 'WEB/new_entry.html', context)        

@login_required
def edit_entry(request, entry_id):
    entry=Entry.objects.get(id=entry_id)

    dado=entry.dados

    if dado.owner!=request.user:
        raise Http404

    if request.method!='POST':
        #Requisição inicial; preenche previamente o formulário com a entrada atual
        form=EntryForm(instance=entry)

    else:

        #Dados de Post submetidos; processa os dados

        form=EntryForm(instance=entry, data=request.POST)
        if form.is_valid():
            form.save()

            return HttpResponseRedirect(reverse('dado', args=[dado.id]))
        

    context={'entry': entry, 'dado':dado, 'form':form}
    return render(request, 'WEB/edit_entry.html', context)

def deletar_entrada(request, entry_id):
    entrada=get_object_or_404(Entry, id=entry_id)
    if request.method=='POST':
        entrada.delete()
        return redirect("dados")
    context={"entrada":entrada}
    return render(request, "WEB/confirmar_delete.html", context)


def exportar_pdf(request, pk):
    entry = get_object_or_404(Entry, pk=pk)
    html = render_to_string("WEB/pdf_template.html", {"entry": entry})
    pdf = HTML(string=html).write_pdf()

    response = HttpResponse(pdf, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename=entrada_{entry.pk}.pdf'
    return response