<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>confirmacion de Registro Alumnos</title>
</head>
<body>

El alumno con nombre <strong> ${elAlumno.nombre}</strong> y apellido <strong> ${elAlumno.apellido} </strong> se a registrado con exito!! 
<br>
La asignatura escogida es: <strong>${elAlumno.optativa }</strong>		
<br>
El genero con el que se identifica es: <strong>${elAlumno.genero }</strong>
<br>
Los idiomas elegidos por el alumno son: <strong>${elAlumno.idiomasAlumno} }</strong>
		
		
		
</body>
</html>