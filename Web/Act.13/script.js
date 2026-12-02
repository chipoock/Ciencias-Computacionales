//MODOS DE EJECUCIÓN DE JAVASCRIPT
//'use strict'

console.log(5+5);

let variable = 5+5;
console.log(variable);


console.log("Hola mundo desde javascript");
document.write("<h1> Hola mundo desde JS a documento de HTML </h1>");
console.error("Mi error");

//TIPOS DE DATOS
let hello = "Hello World"; //LENGUAJE NO TIPIFICADO
hello = hello + ", desde JS"
console.log(hello);

//Números y operaciones
let numero1 = 100;
numero2 = 10;

console.log("La suma es: "+ (numero1+numero2));
console.log("La multiplicación es: " + (numero1 * numero2));
console.log("La división es: " + (numero1 / numero2));
console.log("El módulo es: " + (numero1 % numero2));

//Booleanos y condicionales

let booleano = true;
if(10>6 && booleano == true){
    console.log(true);
}else if(booleano == false){
    console.log(false);
}else{
    console.log("no es booleano");
}

let tipoTarjeta = "Credit Card";
switch(tipoTarjeta){
    case "Debit Card":
        console.log("Tarjeta de débito");
        break;
    case "Credit Card":
        console.log("Tarjeta de crédito");
        break;
    default:
        console.log("no existe esa opción");
}

//Arrays
let nombres = ['joe','ryan','martha'];
console.log(nombres);

nombres[1] = "cesar";
console.log(nombres);

let nombres2 = ['joe2','ryan2','martha2','Andrea','Alfredo'];
nombres = nombres.concat(nombres2);
console.log(nombres);

nombres2.splice(2,2)//primer parametro = la posición desde donde se va a inicar el corte, segundo parametro (opcional) = 
console.log(nombres2);
nombres2.push("Ricardo");
console.log(nombres2);

//CICLOS

for(let i = 0; i<nombres.length; i++){
    console.log("Elemento "+i+" "+nombres[i]);
}

console.log("----------------------------------");

nombres.forEach(element => {
    console.log(element);
});

console.log("-----------------------------------");

let contador = 0;
while(contador < nombres.length){
    console.log(nombres[contador]);
    contador++;
}

//OBJETOS ----- clave : valor

let objetoUsr = {
    "username":"ryan",
    "score":70,
    "hour":100,
}

console.log(objetoUsr);
//añadir propiedad
objetoUsr.profesional = true;
console.log(objetoUsr);

let objetoUsr2 = new Object();
objetoUsr2.username = "cesar";
objetoUsr2.score = 100;
objetoUsr2.hour = 50;
objetoUsr2.profesional = false;
console.log(objetoUsr2);

objetoUsr2.score = 90;
objetoUsr2.username = "césar cortez";
console.log(objetoUsr2);
console.log(objetoUsr2.username);


class Usuario{
    constructor(username,score,hour,profesional){
        this.username = username;
        this.score = score;
        this.hour = hour;
        this.profesional = profesional;
    }

    //métodos
    getName(){
        return this.username;
    }
    setName(nombre){
        this.username = nombre;
    }
}

let objetoUsr3 = new Usuario("Alfredo",100,30,false);
console.log(objetoUsr3);
console.log(objetoUsr3.getName());
objetoUsr3.setName("Fernando");
console.log(objetoUsr3.getName());

//ALCANCE DE LAS VARIABLES
// VAR   VS   LET
//LET tiene un alcance dentro de un bloque
//VAR tiene alcance global

var a = 5;
var b = 10;

if(a == 5){
    let a = 4;//alcance dentro del bloque if
    var b = 1; // alcance global
    console.log(a);//4
    console.log(b);//1
}
console.log(a);//5
console.log(b);//1

//CONSTANTES
const PI = 3.1416;
console.log(PI);
//PI = 4;
//console.log(PI)//error en consola;

//ESCRITURA Y CONTROL DE ELEMENTOS EN EL DOCUMENTO HTML

document.write(PI + "<br>");
document.write(objetoUsr3 + "<br>");
document.write(objetoUsr3.username + "<br>");
document.write(objetoUsr3.score + "<br>");

document.getElementById("username").value = objetoUsr3.username;

document.getElementById("botonDes").innerText = "Desactivar";
document.getElementById("botonDes").style.backgroundColor = "green";
document.getElementById("botonDes").style.color = "white";

function desactivarBtn(){
    let opc = prompt("Desactivar? 1 = SI , 0 = No");
    if(opc == "1"){
        document.getElementById("botonDes").disabled = true;
        document.getElementById("botonDes").style.backgroundColor = "red";
        document.getElementById("act").innerText = "Inactivo" ;

        document.getElementById("botonAct").hidden = false;
        document.getElementById("botonAct").style.backgroundColor = "blue";
        document.getElementById("botonAct").style.color = "white";
    }
}

function activarBtn(){
    document.getElementById("botonDes").disabled = false;
    document.getElementById("botonAct").hidden = true;
    document.getElementById("act").innerText = "Activo";

    document.getElementById("botonDes").style.backgroundColor = "green";
}

function escribirDatosConEvento(elementoH1){
    let nombre = prompt("Cuál es tu nombre?");
    elementoH1.innerText = "Hola " + nombre;
}
