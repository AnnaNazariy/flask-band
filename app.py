from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Тимчасове зберігання альбомів
albums = [
    {"id": 1, "title": "Перший альбом", "year": 2010, "description": "Наш дебютний запис"},
    {"id": 2, "title": "Другий альбом", "year": 2014, "description": "Нові експерименти"}
]


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/history')
def history():
    return render_template('history.html')


@app.route('/albums')
def albums_list():
    return render_template('albums.html', albums=albums)


@app.route('/albums/add', methods=['GET', 'POST'])
def add_album():
    if request.method == 'POST':
        new_id = max([a["id"] for a in albums]) + 1 if albums else 1
        new_album = {
            "id": new_id,
            "title": request.form['title'],
            "year": request.form['year'],
            "description": request.form['description']
        }
        albums.append(new_album)
        return redirect(url_for('albums_list'))
    return render_template('album_form.html', action="Додати")


@app.route('/albums/edit/<int:id>', methods=['GET', 'POST'])
def edit_album(id):
    album = next((a for a in albums if a["id"] == id), None)
    if not album:
        return "Альбом не знайдено"
    if request.method == 'POST':
        album["title"] = request.form['title']
        album["year"] = request.form['year']
        album["description"] = request.form['description']
        return redirect(url_for('albums_list'))
    return render_template('album_form.html', album=album, action="Редагувати")


@app.route('/albums/delete/<int:id>')
def delete_album(id):
    global albums
    albums = [a for a in albums if a["id"] != id]
    return redirect(url_for('albums_list'))


if __name__ == '__main__':
    app.run(debug=True)
