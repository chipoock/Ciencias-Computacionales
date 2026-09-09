<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<%@ taglib prefix="form" uri="http://www.springframework.org/tags/form" %>
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Formulario de Registro</title>
</head>
<body>


<form:form action="procesarFormulario" modelAttribute="elAlumno">

	Nombre: <form:input path="nombre" />
	
	<br/><br/><br/>
	
	Apellido: <form:input path="apellido" />
	
	<br/><br/><br/>
	
	Asignaturas Optativas: <br/>
	
	<form:select path="optativa" multiple="true">
	
		<form:option value="Diseño" label="Diseño"/>
		<form:option value="SistemasOperativos" label="Sistemas Operativos"/>
		<form:option value="programacionWeb" label="programacion Web"/>
	
	
	</form:select>
	
		<br/><br/><br/>
		
		Hombre <form:radiobutton path="genero" value="hombre"/>
		Mujer <form:radiobutton path="genero" value="Mujer"/>
		Neutro <form:radiobutton path="genero" value="Neutro"/>
		Prefiero no decirlo <form:radiobutton path="genero" value="noDecir"/>
		
		<br/><br/><br/>
	
		Ingles <form:checkbox path="idiomasAlumno" value="ingles"/>
		Frances <form:checkbox path="idiomasAlumno" value="frances"/>
		Japones <form:checkbox path="idiomasAlumno" value="japones"/>
	
	
		<br/><br/><br/>
	
	
	<input type="submit" value="Enviar"/>
	
 </form:form>

</body>
</html>