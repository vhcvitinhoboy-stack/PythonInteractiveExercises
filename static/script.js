document.addEventListener('DOMContentLoaded', function() {
    const exerciseLinks = document.querySelectorAll('.exercise-link');
    const exerciseTitle = document.getElementById('exercise-title');
    const exerciseFormContainer = document.getElementById('exercise-form-container');
    const exerciseOutput = document.getElementById('exercise-output');

    let currentExercise = null;

    const exerciseInputFields = {
        'ex1': [{ name: 'birth_year', label: 'Ano de Nascimento', type: 'number' }],
        'ex2': [
            { name: 'num1', label: 'Primeiro Número', type: 'text' },
            { name: 'num2', label: 'Segundo Número', type: 'text' },
            { name: 'operation', label: 'Operação', type: 'select', options: ['+', '-', '*', '/'] }
        ],
        'ex3': [{ name: 'number', label: 'Número Inteiro', type: 'number' }],
        'ex4': [
            { name: 'note1', label: 'Nota 1', type: 'text' },
            { name: 'note2', label: 'Nota 2', type: 'text' },
            { name: 'note3', label: 'Nota 3', type: 'text' }
        ],
        'ex5': [{ name: 'number', label: 'Número para Tabuada', type: 'number' }],
        'ex6': [{ name: 'celsius', label: 'Temperatura em Celsius', type: 'text' }],
        'ex7': [
            { name: 'num1', label: 'Número 1', type: 'text' },
            { name: 'num2', label: 'Número 2', type: 'text' },
            { name: 'num3', label: 'Número 3', type: 'text' },
            { name: 'num4', label: 'Número 4', type: 'text' },
            { name: 'num5', label: 'Número 5', type: 'text' }
        ],
        'ex8': [
            { name: 'weight', label: 'Peso (kg)', type: 'text' },
            { name: 'height', label: 'Altura (m)', type: 'text' }
        ]
    };

    exerciseLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            currentExercise = this.dataset.exercise;
            exerciseTitle.textContent = currentExercise.replace('ex', 'Exercício ');
            exerciseOutput.textContent = ''; // Clear previous output
            renderForm(currentExercise);
        });
    });

    function renderForm(exerciseName) {
        let formHtml = `<form id="exercise-input-form" class="mb-3">`;
        const fields = exerciseInputFields[exerciseName];

        if (fields) {
            fields.forEach(field => {
                formHtml += `<div class="mb-3">`;
                formHtml += `<label for="${field.name}" class="form-label">${field.label}:</label>`;
                if (field.type === 'select') {
                    formHtml += `<select class="form-select" id="${field.name}" name="${field.name}">`;
                    field.options.forEach(option => {
                        formHtml += `<option value="${option}">${option}</option>`;
                    });
                    formHtml += `</select>`;
                } else {
                    formHtml += `<input type="${field.type}" class="form-control" id="${field.name}" name="${field.name}" required>`;
                }
                formHtml += `</div>`;
            });
            formHtml += `<button type="submit" class="btn btn-primary">Executar</button>`;
        } else {
            formHtml += `<p>Nenhum campo de entrada definido para este exercício.</p>`;
            formHtml += `<button type="submit" class="btn btn-primary">Executar</button>`; // Still allow execution if no inputs
        }
        formHtml += `</form>`;
        exerciseFormContainer.innerHTML = formHtml;

        document.getElementById('exercise-input-form').addEventListener('submit', function(e) {
            e.preventDefault();
            const formData = new FormData(this);
            const inputs = {};
            for (let [key, value] of formData.entries()) {
                inputs[key] = value;
            }
            
            runSelectedExercise(currentExercise, inputs);
        });
    }

    function runSelectedExercise(exerciseName, inputs) {
        exerciseOutput.textContent = 'Executando...';
        fetch('/api/run_exercise', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                exercise_name: exerciseName,
                inputs: inputs
            })
        })
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                exerciseOutput.textContent = 'Erro: ' + data.error;
                exerciseOutput.classList.add('text-danger');
            } else {
                exerciseOutput.textContent = data.output;
                exerciseOutput.classList.remove('text-danger');
            }
        })
        .catch(error => {
            console.error('Erro na requisição:', error);
            exerciseOutput.textContent = 'Erro de conexão com o servidor.';
            exerciseOutput.classList.add('text-danger');
        });
    }
});
