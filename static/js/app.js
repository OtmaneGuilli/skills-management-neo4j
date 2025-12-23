// API Base URL
const API_URL = 'http://localhost:5000/api';

// Charger les statistiques
async function loadStatistics() {
    try {
        const response = await fetch(`${API_URL}/statistics`);
        const stats = await response.json();

        document.getElementById('stat-employees').textContent = stats.emp_count || 0;
        document.getElementById('stat-skills').textContent = stats.skill_count || 0;
        document.getElementById('stat-projects').textContent = stats.proj_count || 0;
        document.getElementById('stat-relations').textContent = stats.relations_count || 0;
    } catch (error) {
        console.error('Erreur:', error);
    }
}

// Charger les employés
async function loadEmployees() {
    try {
        const response = await fetch(`${API_URL}/employees`);
        const employees = await response.json();

        const html = `
            <table class="table table-hover">
                <thead class="table-primary">
                    <tr>
                        <th>ID</th>
                        <th>Nom</th>
                        <th>Poste</th>
                        <th>Email</th>
                        <th>Expérience</th>
                        <th>Actions</th>
                    </tr>
                </thead>
                <tbody>
                    ${employees.map(emp => `
                        <tr>
                            <td>${emp.id}</td>
                            <td>${emp.name}</td>
                            <td><span class="badge bg-info">${emp.position}</span></td>
                            <td>${emp.email}</td>
                            <td>${emp.experience_years} ans</td>
                            <td>
                                <button class="btn btn-sm btn-info" onclick="viewEmployee('${emp.id}')">
                                    <i class="bi bi-eye"></i>
                                </button>
                                <button class="btn btn-sm btn-danger" onclick="deleteEmployee('${emp.id}')">
                                    <i class="bi bi-trash"></i>
                                </button>
                            </td>
                        </tr>
                    `).join('')}
                </tbody>
            </table>
        `;

        document.getElementById('employees-list').innerHTML = html;
    } catch (error) {
        console.error('Erreur:', error);
    }
}

// Charger les compétences
async function loadSkills() {
    try {
        const response = await fetch(`${API_URL}/skills`);
        const skills = await response.json();

        const html = `
            <table class="table table-hover">
                <thead class="table-success">
                    <tr>
                        <th>ID</th>
                        <th>Nom</th>
                        <th>Catégorie</th>
                        <th>Niveau</th>
                    </tr>
                </thead>
                <tbody>
                    ${skills.map(skill => `
                        <tr>
                            <td>${skill.id}</td>
                            <td>${skill.name}</td>
                            <td><span class="badge bg-success">${skill.category}</span></td>
                            <td>${skill.difficulty_level}</td>
                        </tr>
                    `).join('')}
                </tbody>
            </table>
        `;

        document.getElementById('skills-list').innerHTML = html;
    } catch (error) {
        console.error('Erreur:', error);
    }
}

// Charger les projets
async function loadProjects() {
    try {
        const response = await fetch(`${API_URL}/projects`);
        const projects = await response.json();

        // Charger aussi la liste pour le matching
        const select = document.getElementById('project-select');
        select.innerHTML = '<option value="">-- Choisir un projet --</option>' +
            projects.map(p => `<option value="${p.id}">${p.name}</option>`).join('');

        const html = `
            <div class="row">
                ${projects.map(proj => `
                    <div class="col-md-4 mb-3">
                        <div class="card">
                            <div class="card-body">
                                <h5 class="card-title">${proj.name}</h5>
                                <p class="card-text">${proj.description}</p>
                                <span class="badge ${proj.status === 'In Progress' ? 'bg-warning' : 'bg-success'}">
                                    ${proj.status}
                                </span>
                            </div>
                        </div>
                    </div>
                `).join('')}
            </div>
        `;

        document.getElementById('projects-list').innerHTML = html;
    } catch (error) {
        console.error('Erreur:', error);
    }
}

// Ajouter un employé
async function addEmployee() {
    const employee = {
        id: document.getElementById('emp-id').value,
        name: document.getElementById('emp-name').value,
        email: document.getElementById('emp-email').value,
        position: document.getElementById('emp-position').value,
        experience_years: parseInt(document.getElementById('emp-experience').value)
    };

    try {
        const response = await fetch(`${API_URL}/employees`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(employee)
        });

        if (response.ok) {
            alert('Employé créé avec succès !');
            bootstrap.Modal.getInstance(document.getElementById('addEmployeeModal')).hide();
            loadEmployees();
        } else {
            alert('Erreur lors de la création');
        }
    } catch (error) {
        console.error('Erreur:', error);
        alert('Erreur de connexion');
    }
}

// Supprimer un employé
async function deleteEmployee(id) {
    if (!confirm(`Supprimer l'employé ${id} ?`)) return;

    try {
        const response = await fetch(`${API_URL}/employees/${id}`, {method: 'DELETE'});
        if (response.ok) {
            alert('Employé supprimé');
            loadEmployees();
        }
    } catch (error) {
        console.error('Erreur:', error);
    }
}

// Voir les détails d'un employé
async function viewEmployee(id) {
    try {
        const response = await fetch(`${API_URL}/employees/${id}`);
        const emp = await response.json();

        const skillsHtml = emp.skills.map(s =>
            `<li>${s.skill} - Niveau ${s.level}/5 (${s.years} ans)</li>`
        ).join('');

        alert(`${emp.name}\n${emp.position}\n\nCompétences:\n${emp.skills.map(s => `- ${s.skill} (${s.level}/5)`).join('\n')}`);
    } catch (error) {
        console.error('Erreur:', error);
    }
}

// Trouver des employés qualifiés
async function findQualifiedEmployees() {
    const projectId = document.getElementById('project-select').value;
    if (!projectId) return;

    try {
        const response = await fetch(`${API_URL}/projects/${projectId}/qualified`);
        const candidates = await response.json();

        const html = `
            <h4 class="mt-4">Employés qualifiés</h4>
            <table class="table table-hover">
                <thead class="table-primary">
                    <tr>
                        <th>Nom</th>
                        <th>Poste</th>
                        <th>Compétences matchées</th>
                        <th>Niveau moyen</th>
                    </tr>
                </thead>
                <tbody>
                    ${candidates.map(c => `
                        <tr>
                            <td>${c.name}</td>
                            <td>${c.position}</td>
                            <td><span class="badge bg-primary">${c.matched_skills}</span></td>
                            <td><span class="badge bg-success">${c.average_proficiency}/5</span></td>
                        </tr>
                    `).join('')}
                </tbody>
            </table>
        `;

        document.getElementById('matching-results').innerHTML = html;
    } catch (error) {
        console.error('Erreur:', error);
    }
}

// Navigation entre sections
function showSection(section) {
    document.querySelectorAll('.content-section').forEach(s => s.style.display = 'none');
    document.getElementById(section + '-section').style.display = 'block';

    document.querySelectorAll('.list-group-item').forEach(item => {
        item.classList.remove('active');
    });
    event.target.classList.add('active');

    // Charger les données
    if (section === 'dashboard') loadStatistics();
    if (section === 'employees') loadEmployees();
    if (section === 'skills') loadSkills();
    if (section === 'projects') loadProjects();
}

// Initialisation
document.addEventListener('DOMContentLoaded', () => {
    loadStatistics();
});