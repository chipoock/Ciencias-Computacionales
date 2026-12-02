var miNumero = 10;
console.log(miNumero);

document.write("<h1>Hola Mundo desde JavaScript</h1>");

console.warn("ADVERTENCIA");
console.error("MI ERROR");

// String Variables

var miString = "Hola Mundo";
miString += ", desde JS " + miNumero;
console.log(miString); 

var num1 = 100;
var num2 = 10;
 
console.log("La Suma es: " + (num1 + num2));
console.log("La Resta es: " + (num1 - num2));
console.log("La Multiplicación es: " + (num1 * num2));
console.log("La Divición es: " + (num1 / num2));
console.log("La Modulo es: " + (num1 % num2));


//ARRAYS IN JAVASCRIPT

var nombres = ['Cesar','Isaac','Aide'];
console.log(nombres);
console.table(nombres);

/*nombres = ['Cesar','Isaac','Aide', 20, true, [], {}];
//nombres = 20.5;
console.log(nombres); */


//CONCATENAR ARREGLOS
var nombres2 = ['isaac','joshua','bryan'];
nombres = nombres.concat(nombres2);
console.table(nombres);


nombres.splice(3); //Corta a partir de la 3ra posicion.
nombres.push("Maria");  //Agrega mas
nombres.splice(2,1); //Corta a partir de la 2da posicion y cuantos elementos quieres cortar.
console.table(nombres);

// OPERADOR SPREAD

const arrayNums = [1,2,3];
const arrayNums2 = [3,4,5];

console.log(arrayNums);
console.log(...arrayNums);

const arrayNumsSpread = [...arrayNums,...arrayNums2];
console.log(arrayNumsSpread);


//REST Operador

function testRest(nombre, apellido,...otrosParametros){

    console.log(nombre,apellido);
    console.log(otrosParametros);

}

console.log(testRest("Isaac","Rivas",12,true, "HolaMundoRest"));

//Metodos
var val1 = 10;
var val2 = 20;

function sumaValores(val1,val2){
    return val1+val2;

}

var sum = sumaValores(val1,val2);
console.log(sum);

var sum2 = (val1, val2) => { //Otra forma de escribir funciones
    return val1 + val2
} 

console.log(sum2(val1,val2));


var sum3 = (val1, val2) => val1 + val2; //Otra forma de escribir funciones

console.log(sum3(val1,val2));


//Objetos

var objetosVar = {  
    "userName": "isaac",
    "score": 70,
    "PlayTime": 100
}

objetosVar.profecional = false;
console.log(objetosVar);


class ObjetoUsario{


    constructor(userName,score,PlayTime, profecional){
        this.userName = userName;
        this.score = score;
        this.PlayTime = PlayTime;
        this.profecional = profecional;

    }

    getName(){
        return this.userName;
    }


}

var user = new ObjetoUsario("Chipoock",100, 32, true);

console.log(user);

//ALCANC DE VARIABLES (var vs let)


var a = 5;
var b = 10;


if(a == 5){
    let a = 4;
    var b = 1;
    console.log(a);
    console.log(b);


}
    console.log(a);
    console.log(b);


