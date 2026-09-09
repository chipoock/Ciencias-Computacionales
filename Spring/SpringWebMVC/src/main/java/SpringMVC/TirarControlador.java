package SpringMVC;

import javax.servlet.http.HttpServletRequest;

import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.RequestMapping;


@Controller
@RequestMapping("/secundario")
public class TirarControlador {

	
	
	
	@RequestMapping("/procesarFormularioV2")
	public String procesarFormularioV2(HttpServletRequest request, Model modelo) {
		
		//UTILIZANDO REQUEST PARA AÑADIR MAS ELEMENTOS A LO QUE INTRODUJE EL USUARIO
		
		String nombre = request.getParameter("nombreAlumno");
				
				nombre += " es el peor Alumno ";
		
		String msFinal = "Quien es el peor alumno? " + nombre;
		
		//AGREGANDO INFORMACION DE DAOTOS AL MODELO
		
		modelo.addAttribute("msClaro", msFinal);
		
		
		return "AlumnosSpring";
	}

	
	
	
}
