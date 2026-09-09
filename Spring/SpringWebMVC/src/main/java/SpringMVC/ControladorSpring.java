package SpringMVC;

import javax.servlet.http.HttpServletRequest;

import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.RequestMapping;


@Controller
@RequestMapping("/principal")
public class ControladorSpring {
	

	@RequestMapping("/muestraFormulario") 
	public String muestraFormulario() { //PROPORCIONA EL FORMULARIO
		
		return "AlumnosFormulario"; //RETORNA LA PAGINA CON EL NOMBRE Y .JSP QUE SE ENCUENTRA EN LA VISTA
		
	}
	
	
	
	@RequestMapping("/procesarFormulario")
	public String procesarFormulario() {
		
		return "AlumnosSpring";
		
	}
	
	
	@RequestMapping("/procesarFormularioV2")
	public String procesarFormularioV2(HttpServletRequest request, Model modelo) {
		
		//UTILIZANDO REQUEST PARA AÑADIR MAS ELEMENTOS A LO QUE INTRODUJE EL USUARIO
		
		String nombre = request.getParameter("nombreAlumno");
				
				nombre += " es el Mejor Alumno ";
		
		String msFinal = "Quien es el mejor alumno? " + nombre;
		
		//AGREGANDO INFORMACION DE DAOTOS AL MODELO
		
		modelo.addAttribute("msClaro", msFinal);
		
		
		return "AlumnosSpring";
	}

	
	
	
}
