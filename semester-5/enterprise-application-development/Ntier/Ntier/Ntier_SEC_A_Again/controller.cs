using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using BO;
using DA;
using BL;
using PL;
using Microsoft.Data.SqlClient;
using Microsoft.IdentityModel.Tokens;
namespace Ntier_SEC_A_Again
{
    class car
    {
        public int id;
        public string name;

    }
    class bike
    {

    }
    internal class controller
    {

        public static void Main(string[] args)
        {
            //car c;

            //c =new car();

            //var temp1 = 10;
            //var temp2 = 10.3;
            //var temp3 = new car();
            //var temp4 = new bike();

            //bool check = true;
            //while(check)
            //{
            //    person p1 = new person();
            //    inputout.input(p1);
            //    logic.calculate(p1);
            //    data.save(p1);


            //}

            Console.WriteLine("Username");
            string uname = Console.ReadLine();

            Console.WriteLine("password");
            string pass = Console.ReadLine();

            SqlConnection con = new SqlConnection("Data Source=(localdb)\\MSSQLLocalDB;Initial Catalog=SEC_A;Integrated Security=True;Connect Timeout=30;Encrypt=False;Trust Server Certificate=False;Application Intent=ReadWrite;Multi Subnet Failover=False");
            con.Open();


            string query = $"select * from tbl_cre where username = @u and password = @p";
            SqlCommand cmd = new SqlCommand(query, con);

            SqlParameter p1 = new SqlParameter("u", uname);
            SqlParameter p2 = new SqlParameter("p", pass);
            cmd.Parameters.Add(p1);
            cmd.Parameters.Add(p2);

            SqlDataReader dr =  cmd.ExecuteReader();


            if (dr.HasRows)
            {
                Console.WriteLine("login");
            }
            else
            {
                Console.WriteLine("Failed");
            }


            con.Close();




        }
    }
}
