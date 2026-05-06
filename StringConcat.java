import java.rmi.*;

public interface StringConcat extends Remote {
    String concatenate(String s1, String s2) throws RemoteException;
}
