import java.util.List;

public class Etiquetas {

    int noCaben(List<String> textos, int maximo) {
        int total = 0;
        for (String texto : textos) {
            if (texto.length() > maximo) {
                total++;
            }
        }
        return total;
    }

    public static void main(String[] args) {
        List<String> textos = List.of("Begoña", "Luis", "Colegio Miguel de Cervantes");
        System.out.println(new Etiquetas().noCaben(textos, 25));
    }
}
