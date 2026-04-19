from django.shortcuts import render, redirect
from django.http import HttpResponse

items_list = []
pos = 0


def home(request):
    context = {}
    print(type(context))
    global pos

    if request.method == 'POST':
        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        age = request.POST.get('age')
        gender = request.POST.get('gender')

        languages = request.POST.getlist('languages')
        languages = ", ".join(languages)

        if fname and lname and age:
            pos += 1
            items_list.append(
                (pos, fname, lname, age, gender, languages)
            )
        else:
            context['message'] = "Empty value not allowed"

    if items_list:
        context['items'] = items_list

    return render(request, "home/index.html", context)


def edit_view(request, item_id):
    item_id = int(item_id)

    item = None
    index = None

    for i in range(len(items_list)):
        if items_list[i][0] == item_id:
            item = items_list[i]
            index = i
            break

    if index is None:
        return HttpResponse("Item not found", status=404)

    if request.method == 'POST':
        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        age = request.POST.get('age')
        gender = request.POST.get('gender')

        languages = request.POST.getlist('languages')
        languages = ", ".join(languages)

        items_list[index] = (
            item_id,
            fname,
            lname,
            age,
            gender,
            languages
        )

        return redirect('home')

    return render(request, 'home/edit_item.html', {'item': item})
def delete_view(request, item_id):
    global items_list
    items_list = [item for item in items_list if item[0] != item_id]
    return redirect('home')