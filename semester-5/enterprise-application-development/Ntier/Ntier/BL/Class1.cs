using BO;
namespace BL
{
    public class logic
    {
        public static void calculate(person temp)
        {
            if(temp.Age > 30)
            {
                temp.Salary = 50000;
            }
            else
            {
                temp.Salary = 30000;
            }
        }

    }
}
