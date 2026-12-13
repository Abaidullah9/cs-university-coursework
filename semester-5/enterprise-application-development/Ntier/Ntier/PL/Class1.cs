using BO;
namespace PL
{
    public class inputout
    {

        public static void input(person temp)
        {
            Console.WriteLine("Enter name:");
            temp.Name = Console.ReadLine();
            Console.WriteLine("Enter Age:");
            temp.Age = Convert.ToInt32(Console.ReadLine());
        }

    }
}
