/* without event flags

let title = document.querySelector('h1');
let container = document.querySelector('#container');
let edit = container.querySelector('#edit');

function handler() {
    let currentText = title.textContent;
    title.innerHTML = `<input id="h1-text" type="text" name="user-input" value="${currentText}">`;
    container.innerHTML = `<button id="save">Save</button>`;

    container.querySelector('#save').addEventListener('click', function() {
        let input = title.querySelector('input');
        let content = input.value;
        title.textContent = content;
        container.innerHTML = `<button id="edit">Edit</button>`;
        let newedit = container.querySelector('#edit');
        newedit.addEventListener('click', handler);
    });
}

edit.addEventListener('click', handler);

*/

/* With event flags */

let title = document.querySelector('h1');
let edit = document.querySelector('#edit');

let isEditing = false;

edit.addEventListener('click', function() {
    if(!isEditing) {
        isEditing = true;
        title.innerHTML = `<input id="input" type="text" name="user-input">`;
        edit.innerHTML = "Save";
    }
    else {
        let input = title.querySelector('input');
        let content = input.value;
        title.textContent = content;
        
        edit.innerHTML = "Edit";
        isEditing = false;
    }
});