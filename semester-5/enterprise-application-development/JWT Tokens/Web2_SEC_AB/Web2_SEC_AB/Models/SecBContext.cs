using System;
using System.Collections.Generic;
using Microsoft.EntityFrameworkCore;

namespace Web2_SEC_AB.Models;

public partial class SecBContext : DbContext
{
    public SecBContext()
    {
    }

    public SecBContext(DbContextOptions<SecBContext> options)
        : base(options)
    {
    }

    public virtual DbSet<TblLogin> TblLogins { get; set; }

    public virtual DbSet<TblPerson> TblPeople { get; set; }

    protected override void OnConfiguring(DbContextOptionsBuilder optionsBuilder)
#warning To protect potentially sensitive information in your connection string, you should move it out of source code. You can avoid scaffolding the connection string by using the Name= syntax to read it from configuration - see https://go.microsoft.com/fwlink/?linkid=2131148. For more guidance on storing connection strings, see https://go.microsoft.com/fwlink/?LinkId=723263.
        => optionsBuilder.UseSqlServer("Server=(localdb)\\MSSQLLocalDB;Initial Catalog=SEC_B;Integrated Security=True;Connect Timeout=30;Encrypt=False;Trust Server Certificate=False;Application Intent=ReadWrite;Multi Subnet Failover=False");

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        modelBuilder.Entity<TblLogin>(entity =>
        {
            entity.HasKey(e => e.PkUid).HasName("PK__tbl_logi__D03479ED4EEAE8A4");

            entity.ToTable("tbl_login");

            entity.Property(e => e.PkUid).HasColumnName("pk_uid");
            entity.Property(e => e.CheckAdmin).HasColumnName("check_admin");
            entity.Property(e => e.Password)
                .HasMaxLength(50)
                .IsUnicode(false)
                .HasColumnName("password");
            entity.Property(e => e.Username)
                .HasMaxLength(50)
                .IsUnicode(false)
                .HasColumnName("username");
        });

        modelBuilder.Entity<TblPerson>(entity =>
        {
            entity.HasKey(e => e.PkId).HasName("PK__tbl_pers__15425D46CE81220B");

            entity.ToTable("tbl_person");

            entity.Property(e => e.PkId).HasColumnName("pk_Id");
            entity.Property(e => e.Age).HasColumnName("age");
            entity.Property(e => e.Name)
                .HasMaxLength(100)
                .IsUnicode(false)
                .HasColumnName("name");
            entity.Property(e => e.Salary).HasColumnName("salary");
        });

        OnModelCreatingPartial(modelBuilder);
    }

    partial void OnModelCreatingPartial(ModelBuilder modelBuilder);
}
