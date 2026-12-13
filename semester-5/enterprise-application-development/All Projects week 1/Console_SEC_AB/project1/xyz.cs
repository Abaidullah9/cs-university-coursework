using danish;
using ali;
using System;
using System.Net.Http.Headers;
using fraz;
namespace fraz
{
    class person
    {
        private string name;
        private int salary;

        public string Name
        {
            get
            {
                return name;
            }
            set
            {
                name = value;
            }


        }


        public int Salary
        {
            get
            {
                return salary;
            }
            set
            {
                if (value < 0)
                {
                    salary = 0;
                }
                else
                {

                    salary = value;
                }
            }
        }
    

    }


    internal class car
    {
        internal static void Display ()
        {
          

            
        }
    }
}
namespace ali
{
    class bike
    {

        public static void Main(string[] args)
        {
            try
            {
                person obj = new person();
                Console.Write("Enter salary: ");
                obj.Salary = Convert.ToInt32(Console.ReadLine());
                Console.WriteLine(obj.Salary);
            }
            catch { 
            
            }
            

            for(int i = 0; i < 20; i++)
            { 
                Console.WriteLine("*");

            }




        }

    }
}

namespace danish
{
    class clasroom
    {
        
    }
}