// LABORATORUL 10 - TASK 2, CERINTA 1: citire cos
const cos = JSON.parse(localStorage.getItem("cos_virtual") || "{}");
const ordine = document.getElementById("ordine");
let produse = [];

// LABORATORUL 10 - TASK 2, CERINTA 4: modificare cantitate
function modifica(produs, cantitate) {
    if (cantitate > produs.stoc) {
        alert("Stoc disponibil: " + produs.stoc);
        return;
    }

    if (cantitate === 0) {
        delete cos[produs.id];
    } else {
        cos[produs.id] = cantitate;
    }

    localStorage.setItem("cos_virtual", JSON.stringify(cos));
    afiseaza();
}

function afiseaza() {

    // LABORATORUL 10 - TASK 2, CERINTA 3: ordonare produse
    if (ordine.value === "nume") {
        produse.sort((a, b) => a.nume.localeCompare(b.nume, "ro"));
    } else {
        produse.sort((a, b) => a.pret - b.pret);
    }

    // LABORATORUL 10 - TASK 2, CERINTA 1: afisare produse
    const tabel = document.getElementById("produse-cos");
    tabel.innerHTML = "";

    let total = 0;
    let numar = 0;

    for (const produs of produse) {
        const cantitate = cos[produs.id];

        if (!cantitate) continue;

        const subtotal = produs.pret * cantitate;
        const rand = tabel.insertRow();

        // LABORATORUL 10 - TASK 2, CERINTA 5: link produs
        const link = document.createElement("a");
        link.href = produs.url;
        link.textContent = produs.nume;
        rand.insertCell().appendChild(link);

        rand.insertCell().textContent = cantitate;
        rand.insertCell().textContent = (produs.pret / 100).toFixed(2) + " lei";
        rand.insertCell().textContent = (subtotal / 100).toFixed(2) + " lei";

        // LABORATORUL 10 - TASK 2, CERINTA 4: butoane cos
        const actiuni = rand.insertCell();

        actiuni.innerHTML = '<button>-</button> <button>+</button> <button>Sterge</button>';

        const butoane = actiuni.querySelectorAll("button");

        butoane[0].onclick = () => modifica(produs, cantitate - 1);
        butoane[1].onclick = () => modifica(produs, cantitate + 1);
        butoane[2].onclick = () => modifica(produs, 0);

        // LABORATORUL 10 - TASK 2, CERINTA 2: calcul totaluri
        total += subtotal;
        numar += cantitate;
    }

    document.getElementById("total").textContent = (total / 100).toFixed(2);
    document.getElementById("numar").textContent = numar;
}

// LABORATORUL 10 - TASK 2, CERINTA 3: schimbare ordine
ordine.onchange = afiseaza;

// LABORATORUL 10 - TASK 2, CERINTA 1: preluare produse
const url = new URL(window.location.pathname, window.location.origin);

for (const id of Object.keys(cos)) {
    url.searchParams.append("id", id);
}

if (url.searchParams.has("id")) {
    fetch(url)
        .then(raspuns => raspuns.json())
        .then(date => {
            produse = date;

            // LABORATORUL 10 - TASK 2, CERINTA 4: actualizare stoc
            for (const produs of produse) {
                if (cos[produs.id] > produs.stoc) {
                    alert(produs.nume + " - stoc disponibil: " + produs.stoc);

                    if (produs.stoc === 0) {
                        delete cos[produs.id];
                    } else {
                        cos[produs.id] = produs.stoc;
                    }
                }
            }

            localStorage.setItem("cos_virtual", JSON.stringify(cos));
            afiseaza();
        });
}

// LABORATORUL 10 - TASK 2, CERINTA 1: sincronizare cos
window.addEventListener("storage", function(event) {
    if (event.key === "cos_virtual") {
        window.location.reload();
    }
});

// LABORATORUL 10 - TASK 3, CERINTA 1: transmitere cos
const cumpara = document.getElementById("cumpara");

cumpara.onclick = async function() {
    if (!Object.keys(cos).length) return;

    cumpara.disabled = true;

    try {
        const raspuns = await fetch(window.location.pathname, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": cumpara.dataset.csrf
            },
            body: JSON.stringify(cos)
        });

        if (!raspuns.ok || raspuns.redirected) {
            if (raspuns.status === 400)
                alert(await raspuns.text());
            else if (raspuns.status === 403)
                alert("Verifica autentificarea si reincarca pagina.");
            else
                alert("Comanda nu a putut fi finalizata.");

            return;
        }

        // LABORATORUL 10 - TASK 3, CERINTA 1: golire cos
        await raspuns.json();
        localStorage.removeItem("cos_virtual");
        window.location.reload();

    } catch (eroare) {
        alert("Verifica daca s-a inregistrat comanda inainte de a reincerca.");
    } finally {
        cumpara.disabled = false;
    }
};