<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Respuesta al formulario</title>

<link rel="stylesheet" type="text/css" href="${pageContext.request.contextPath}/recursos/estilos/estilo.css ">
</head>
<body>

Hola ${param.nombreAlumno}, bienvenido al curso de Spring.

<p><br>
<h2>Atención a TODOS!! </h2>
${msClaro}
</p>

<!-- Carga de la imagen usando contextPath -->
<img src="${pageContext.request.contextPath}/recursos/imgs/minecraft.png" alt="Fondsso" />

</body>
</html>