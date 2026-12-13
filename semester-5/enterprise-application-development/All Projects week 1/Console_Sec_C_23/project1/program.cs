using System;
namespace danish
{
    public class book
    {

        public int id;
        public string name;
        public void display(string name)
        {
            Console.WriteLine(name);
        }
        public static void Main(string[] args)
        {
            Console.WriteLine("Enter a number");
            int num = 0;
            num = Convert.ToInt32(Console.ReadLine());

            for (int i = 0; i < num; i++)
            {

                Console.WriteLine("*");
            }


            List<int> list = new List<int>();
            list.Add(10);
            list.Add(25);
            list.Add(31);
            list.Add(47);

            foreach (int temp in list)
            {
                Console.WriteLine(temp);
            }


        }



    }


}