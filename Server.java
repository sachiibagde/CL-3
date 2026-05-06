import java.rmi.*;

public class Server {
    public static void main(String[] args) {
        try {
            StringConcat obj = new StringConcatImpl();

            Naming.rebind("rmi://localhost/StringService", obj);

            System.out.println("Server is ready...");
        } catch (Exception e) {
            System.out.println(e);
        }
    }
}